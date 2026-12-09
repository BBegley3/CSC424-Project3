#Build
FROM golang:1.22-alpine AS build
WORKDIR /src

COPY go.* ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -o /app/go-api .

#Runtime
FROM alpine:latest AS runtime
WORKDIR /app

COPY --from=build /app/go-api .

EXPOSE 9090

CMD ["./go-api"]
