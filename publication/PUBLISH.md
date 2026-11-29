# Publication checklist / Lista de publicación

1. Read the English note, original JSON and forum text. Approve AI-assisted writing and attribution. Do not claim a new prime or mathematical priority.
2. Choose a license for your original code before public publication. Suggested option: MIT for original code if you agree; upstream software remains under its own terms. No license is granted by this draft. For the paper/data, choose separate terms if desired. Consult the upstream license before redistributing any upstream code.
3. Create a new repository at https://github.com/new (suggested name: `mersenne-short-certificate`). Leave it private until review if desired. Upload the extracted files and hidden `.github` directory, not the enclosing ZIP as the only file. GitHub web: Add file > Upload files. Alternatively use `git init`, `git add .`, `git commit -m "Initial research release"`, `git branch -M main`, `git remote add origin <your repository URL>`, `git push -u origin main`.
4. After checking the public repository, optionally tag `v0.1.0` and attach the ZIP as a release asset. Fill in the actual URL in FORUM_POST.txt. Never invent a DOI or an affiliation.
5. Register/log in at https://www.mersenneforum.org/ and select an appropriate mathematical/primality or software discussion section. Prime95's README recommends its software forum for suggestions. Post the prepared text and link to the repo, attaching the paper if permitted. Request review, not a production work assignment. Check forum rules and attachment limits.
6. Encourage independent exact or diversified FFT verification; repeat matched timings with CPU model, OS, compiler, thread count, FFT length, error policy, and multiple alternating runs. Keep failures as well as successes. Do not send the JSON to PrimeNet's PRP proof upload endpoint.

Repository description: Offline deterministic Mersenne primality certificates using a cubic order bound; exact verifier and reproducible gwnum benchmark.

Suggested GitHub topics: mersenne-primes, primality-testing, lucas-lehmer, gwnum, computational-number-theory, reproducibility.

The package is prepared locally only. No account, repository, forum post, or submission has been created.
