import os
for k in sorted(os.environ.keys()):
    val = os.environ[k]
    # mask if it looks like a secret, but print length and first/last chars
    if any(secret in k.lower() for secret in ["key", "secret", "token", "auth", "pass"]):
        masked = val[:4] + "..." + val[-4:] if len(val) > 8 else "***"
        print(f"{k}: {masked} (len={len(val)})")
    else:
        print(f"{k}: {val}")
