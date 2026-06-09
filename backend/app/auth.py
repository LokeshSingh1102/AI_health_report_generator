# from passlib.context import CryptContext

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

hashed = password_hash.hash("my_password")
password_hash.verify("my_password", hashed)



# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     deprecated="auto"
# )


def hash_password(password):
    print(password)
    # password_hash.hash("my_password")
    return password_hash.hash(password)
    # return pwd_context.hash(password)


def verify_password(
    plain_password,
    hashed_password
):
    return password_hash.verify(
        plain_password,
        hashed_password
    )