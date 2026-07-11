import {
BrowserRouter,
Routes,
Route
}
from "react-router-dom";

import RegisterEmployee from "./pages/RegisterEmployee";
import VerifyEmployee from "./pages/VerifyEmployee";
import Home from "./pages/Home";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import EditEmployee from "./pages/EditEmployee";
import Attendance from "./pages/Attendance";
import Employees from "./pages/Employees";
import ViewAttendance from "./pages/ViewAttendance";

function App(){


return(


<BrowserRouter>


<Routes>


<Route path="/" element={<Home/>} />

<Route path="/admin" element={<Login/>} />

<Route path="/dashboard" element={<Dashboard/>} />

<Route path="/register" element={<RegisterEmployee/>} />

<Route path="/verify" element={<VerifyEmployee/>} />

<Route path="/edit/:id" element={<EditEmployee/>} />

<Route path="/attendance" element={<Attendance/>} />

<Route path="/view-attendance" element={<ViewAttendance/>} />

<Route path="/employees" element={<Employees/>} />


</Routes>


</BrowserRouter>


)

}


export default App;