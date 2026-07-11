import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/api";

function EditEmployee() {

    const { id } = useParams();

    const [name, setName] = useState("");
    const [employee, setEmployee] = useState(null);

    const [files, setFiles] = useState([]);

    const [loading, setLoading] = useState(false);

    useEffect(() => {

        loadEmployee();

    }, []);

    const loadEmployee = async () => {

        try {

            const res = await api.get("/employees/");

            const emp = res.data.find(e => e.employee_id === id);

            if (emp) {

                setEmployee(emp);

                setName(emp.name);

            }

        }

        catch (err) {

            console.log(err);

        }

    };


    const updateEmployee = async () => {

        try {

            setLoading(true);

            const form = new FormData();

            form.append("name", name);

            await api.put(`/employees/${id}`, form);

            alert("Employee Updated");

            loadEmployee();

        }

        catch {

            alert("Update Failed");

        }

        finally {

            setLoading(false);

        }

    };


    const uploadFaces = async () => {

        if (files.length === 0) {

            alert("Select images first");

            return;

        }

        try {

            setLoading(true);

            const form = new FormData();

            for (let file of files) {

                form.append("files", file);

            }

            const res = await api.post(

                `/employees/${id}/images`,

                form

            );

            alert(res.data.message);

            setFiles([]);

        }

        catch {

            alert("Upload Failed");

        }

        finally {

            setLoading(false);

        }

    };


    return (

        <div className="container mt-4">

            <div className="card shadow p-4">

                <h2>Manage Employee</h2>

                <hr />

                {employee && (

                    <>

                        <div className="mb-3">

                            <label className="form-label">

                                Employee ID

                            </label>

                            <input

                                className="form-control"

                                value={employee.employee_id}

                                disabled

                            />

                        </div>

                        <div className="mb-3">

                            <label className="form-label">

                                Name

                            </label>

                            <input

                                className="form-control"

                                value={name}

                                onChange={(e) => setName(e.target.value)}

                            />

                        </div>

                        <button

                            className="btn btn-warning"

                            disabled={loading}

                            onClick={updateEmployee}

                        >

                            {

                                loading

                                    ? "Updating..."

                                    : "Save Name"

                            }

                        </button>

                        <hr />

                        <h4>

                            Face Dataset

                        </h4>

                        <p>

                            Add more face images to improve recognition.

                        </p>

                        <input

                            className="form-control"

                            type="file"

                            multiple

                            onChange={(e) =>

                                setFiles(e.target.files)

                            }

                        />

                        <button

                            className="btn btn-primary mt-3"

                            disabled={loading}

                            onClick={uploadFaces}

                        >

                            {

                                loading

                                    ? "Uploading..."

                                    : "Add Face"

                            }

                        </button>

                        <hr />

                        <div className="alert alert-info">

                            Delete individual faces will be added in the next step.

                        </div>

                    </>

                )}

            </div>

        </div>

    );

}

export default EditEmployee;