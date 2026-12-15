import { client } from "./client/client.gen"

client.setConfig({
    baseUrl: "/api",                                 // go through the Vite proxy
    auth: () => localStorage.getItem("token") ?? undefined,  // adds "Authorization: Bearer <token>"
})