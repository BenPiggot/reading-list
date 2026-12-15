import { Outlet, Link } from "react-router";
import './App.css'

function App() {
  // const [count, setCount] = useState(0)

  return (
    <>
        <nav>
            <Link to="/books">Books</Link> | <Link to="/login">Login</Link> |{" "}
            <Link to="/register">Register</Link>
        </nav>
        <section id="center">
            <Outlet />
        </section>
    </>
  )
}

export default App
