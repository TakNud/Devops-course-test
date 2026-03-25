import request

url = "www.test.test"
data = {"key":"values"}

res = request.post(url,data)

print(res)
print("TESTESTEST")

FROM feature-new-app BRANCH