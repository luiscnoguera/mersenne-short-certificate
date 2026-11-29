/* Offline research benchmark. No PrimeNet communications.
   Reconstructed from the successful Colab adapter, with input checks.
   This packaged revision has not been linked to gwnum locally. */
#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <gmp.h>
#include "gwnum.h"
static void fail(const char *msg){fprintf(stderr,"ERROR: %s\n",msg);exit(2);}
static double now(void){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return ts.tv_sec+1e-9*ts.tv_nsec;}
int main(int argc,char **argv){
 if(argc!=7) fail("usage: bench_gwnum p steps input.hex output.hex threads gwnum|gmp");
 char *end; unsigned long p=strtoul(argv[1],&end,10);if(*end||p<5||p>200000000||!(p&1))fail("p");
 unsigned long steps=strtoul(argv[2],&end,10);if(*end||steps>p-2)fail("steps");
 unsigned long threads=strtoul(argv[5],&end,10);if(*end||threads<1||threads>64)fail("threads");
 int exact=!strcmp(argv[6],"gmp");if(!exact&&strcmp(argv[6],"gwnum"))fail("engine");
 mpz_t x,N,t;mpz_inits(x,N,t,NULL);mpz_setbit(N,p);mpz_sub_ui(N,N,1);
 FILE *f=fopen(argv[3],"r");if(!f||!mpz_inp_str(x,f,16))fail("input");int ch;while((ch=fgetc(f))!=EOF)if(ch!=' '&&ch!='\r'&&ch!='\n'&&ch!='\t')fail("trailing input");fclose(f);
 if(mpz_sgn(x)<0||mpz_cmp(x,N)>=0)fail("noncanonical residue");
 double start=now(),seconds,maxerr=0;unsigned long fftlen=0;
 if(exact){
   for(unsigned long k=0;k<steps;k++){mpz_mul(x,x,x);mpz_sub_ui(x,x,2);mpz_mod(x,x,N);}
   seconds=now()-start;
 }else{
   gwhandle h;gwinit(&h);gwset_num_threads(&h,threads);
   if(gwsetup(&h,1.0,2,p,-1))fail("gwsetup");
   fftlen=gwfftlen(&h);
   gwnum a=gwalloc(&h);if(!a)fail("gwalloc");
   uint32_t words=(p+31)/32;uint32_t *buf=calloc((size_t)words+16,sizeof(*buf));if(!buf)fail("calloc");
   size_t nwords=0;mpz_export(buf,&nwords,-1,sizeof(*buf),0,0,x);if(!nwords)nwords=1;
   binarytogw(&h,buf,(uint32_t)nwords,a);gwerror_checking(&h,1);gwsetaddin(&h,-2);
   start=now();
   for(unsigned long k=0;k<steps;k++){
     gw_clear_maxerr(&h);
     gwsquare2(&h,a,a,GWMUL_ADDINCONST | GWMUL_STARTNEXTFFT_IF(k+1<steps));
     double e=gw_get_maxerr(&h);
     if(gw_test_for_error(&h)||!isfinite(e)||e>0.20)fail("gwnum roundoff or arithmetic error");
     if(e>maxerr)maxerr=e;
     if((k+1)%10000==0){fprintf(stderr,"Progress: %lu/%lu | %.2f s\n",k+1,steps,now()-start);fflush(stderr);}
   }
   seconds=now()-start;
   memset(buf,0,((size_t)words+16)*sizeof(*buf));long count=gwtobinary(&h,a,buf,words+16);
   if(count<0||(unsigned long)count>words||gw_test_for_error(&h))fail("conversion");
   mpz_import(x,(size_t)count,-1,sizeof(*buf),0,0,buf);
   if(mpz_sgn(x)<0||mpz_cmp(x,N)>=0)fail("noncanonical output");
   free(buf);gwfree(&h,a);gwdone(&h);
 }
 f=fopen(argv[4],"w");if(!f||!mpz_out_str(f,16,x)||fputc('\n',f)==EOF||fclose(f))fail("output");
 printf("{\"engine\":\"%s\",\"p\":%lu,\"steps\":%lu,\"threads\":%lu,\"fftlen\":%lu,\"seconds\":%.9f,\"max_roundoff\":%.9g,\"zero\":%s}\n",argv[6],p,steps,exact?1:threads,fftlen,seconds,maxerr,mpz_sgn(x)?"false":"true");
 mpz_clears(x,N,t,NULL);return 0;
}
