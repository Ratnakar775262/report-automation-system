import uvicorn


def main():
    uvicorn.run("research_and_analyst.api.main:app", host="127.0.0.1", port=8082)


if __name__ == "__main__":
    main()
