import { useForm } from "@tanstack/react-form"
import { useNavigate } from "react-router"
import { login } from "../client/sdk.gen";

function LoginPage() {
    const navigate = useNavigate();

    const form = useForm({
            defaultValues: {
                email: "",
                password: "",
            },
            onSubmit: async({ value }) => {
                const { email, password } = value;
                const { data, error } = await login({ body: { username: email, password } });

                if (error || !data) {
                    alert("Incorrect email or password");
                    return;
                }

                localStorage.setItem("token", data.access_token);
                navigate("/books");
            }
        })
    
    return (
        <div className="bg-gray-50 pt-6 pb-10 px-4 sm:px-6 lg:px-8">
            <div className="max-w-4xl w-full space-y-8 mb-4">
                <div className="text-center">
                    <h2 className="text-3xl font-bold text-gray-900">Login</h2>
                </div>
            </div>
            <form
                className="bg-white shadow-lg rounded-lg p-8 space-y-6"
                onSubmit={(e) => {
                    e.preventDefault();
                    e.stopPropagation();
                    form.handleSubmit();
                }}
            >
                <div className="form-group grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
                    <div className="space-y-1">
                        <label htmlFor="email" className="block text-sm font-medium text-gray-700">
                            Email
                        </label>
                        <form.Field
                            name="email"
                            children={(field) => (
                                <input
                                    id="email"
                                    value={field.state.value}
                                    onBlur={field.handleBlur}
                                    onChange={(e) => field.handleChange(e.target.value)}
                                    type="email"
                                    placeholder="Email"
                                    className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                                />
                            )}
            
                        />
                    </div>
                </div>
                <div className="form-group grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
                    <div className="space-y-1">
                        <label htmlFor="password" className="block text-sm font-medium text-gray-700">
                            Password
                        </label>
                        <form.Field
                            name="password"
                            children={(field) => (
                                <input
                                    id="password"
                                    value={field.state.value}
                                    onBlur={field.handleBlur}
                                    onChange={(e) => field.handleChange(e.target.value)}
                                    type="password"
                                    placeholder="Password"
                                    className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
                                />
                            )}
            
                        />
                    </div>
                </div>
                <div>
                    <button
                        type="submit" 
                        onClick={form.handleSubmit}
                        className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 border border-blue-700 rounded cursor-pointer"
                    >
                        Login
                    </button>
                </div>
            </form>
        </div>
    )
}

export default LoginPage