var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/api/status", () =>
{
    return Results.Json(new
    {
        service = "dotnet-api",
        status = "ok",
        language = "C# / ASP.NET Core",
        timestamp = DateTime.UtcNow.ToString("o"),
        message = "Hello from the .NET status service!"
    });
});

app.MapGet("/", () => Results.Redirect("/api/status"));

app.Run("http://0.0.0.0:8080");
