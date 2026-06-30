'''import json
import sys

sys.path.append("./input")

from input import generated_code


with open("./tests/test_cases.json") as f:
    tests=json.load(f)


passed=0


for test in tests:

    result = generated_code.add(
        test["a"],
        test["b"]
    )

    if result == test["expected"]:
        passed += 1


total=len(tests)

reward = passed/total


print({
    "passed": passed,
    "total": total,
    "reward": reward
})'''
#phase 1 till here
'''import json
import sys
import time
import traceback
import signal

sys.path.append("./")


result = {
    "status": "",
    "passed_tests": 0,
    "total_tests": 0,
    "runtime": 0,
    "reward": 0
}

def timeout_handler(signum, frame):
    raise TimeoutError("Execution exceeded 5 seconds")


signal.signal(
    signal.SIGALRM,
    timeout_handler
)

signal.alarm(5)
try:

    from input import generated_code


    with open("./tests/test_cases.json") as f:
        tests = json.load(f)


    result["total_tests"] = len(tests)


    start_time = time.time()


    passed = 0


    for test in tests:

        output = generated_code.add(
            test["a"],
            test["b"]
        )


        if output == test["expected"]:
            passed += 1


    end_time = time.time()


    result["runtime"] = round(
        end_time-start_time,
        4
    )


    result["passed_tests"] = passed


    result["reward"] = round(
        passed / len(tests),
        2
    )


    result["status"] = "success"



except Exception as e:


    result["status"] = "runtime_error"

    result["error"] = str(e)

    result["traceback"] = traceback.format_exc()



with open("reward.json","w") as f:

    json.dump(
        result,
        f,
        indent=4
    )

signal.alarm(0)
print(json.dumps(result,indent=4))'''

#phase 1.1 till here
import json
import sys
import time
import traceback
import signal


sys.path.append("./")


result = {
    "status": "",
    "passed_tests": 0,
    "total_tests": 0,
    "runtime": 0,
    "reward": 0
}


def timeout_handler(signum, frame):
    raise TimeoutError("Execution exceeded 5 seconds")


signal.signal(
    signal.SIGALRM,
    timeout_handler
)

signal.alarm(5)


try:

    from input import generated_code


    with open("./tests/test_cases.json") as f:
        tests = json.load(f)


    result["total_tests"] = len(tests)


    start = time.time()


    passed = 0


    for test in tests:


        output = generated_code.solve(
            *test["input"]
        )


        if output == test["expected"]:
            passed += 1



    result["passed_tests"] = passed


    result["runtime"] = round(
        time.time()-start,
        4
    )


    result["reward"] = round(
        passed / len(tests),
        2
    )


    result["status"] = "success"



except Exception as e:


    result["status"] = "runtime_error"

    result["error"] = str(e)

    result["traceback"] = traceback.format_exc()



finally:

    signal.alarm(0)



with open("reward.json","w") as f:

    json.dump(
        result,
        f,
        indent=4
    )


print(json.dumps(result,indent=4))