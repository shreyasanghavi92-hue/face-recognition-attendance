import { useEffect, useState } from "react";
import api from "../api/api";

function ViewAttendance() {

    const [records, setRecords] = useState([]);

    const [employeeId, setEmployeeId] = useState("");

    const [name, setName] = useState("");

    const [date, setDate] = useState("");

    const [sort, setSort] = useState("date");

    const [loading, setLoading] = useState(false);

    const [total, setTotal] = useState(0);


    useEffect(() => {

        loadAttendance();

    }, []);


    const loadAttendance = async () => {

        setLoading(true);

        try {

            const res = await api.get("/attendance", {

                params: {

                    employee_id: employeeId,

                    name,

                    date,

                    sort

                }

            });

            setRecords(res.data.records);

            setTotal(res.data.total_records);

        }

        catch (err) {

            console.log(err);

        }

        finally {

            setLoading(false);

        }

    };


    const clearFilters = () => {

        setEmployeeId("");

        setName("");

        setDate("");

        setSort("date");

        setTimeout(loadAttendance, 100);

    };


    return (

        <div className="container mt-4">

            <div className="card shadow p-4">

                <h2 className="mb-4">

                    Attendance Records

                </h2>


                <div className="row">

                    <div className="col-md-3">

                        <label>

                            Employee ID

                        </label>

                        <input

                            className="form-control"

                            value={employeeId}

                            onChange={(e) =>

                                setEmployeeId(e.target.value)

                            }

                        />

                    </div>


                    <div className="col-md-3">

                        <label>

                            Name

                        </label>

                        <input

                            className="form-control"

                            value={name}

                            onChange={(e) =>

                                setName(e.target.value)

                            }

                        />

                    </div>


                    <div className="col-md-2">

                        <label>

                            Date

                        </label>

                        <input

                            type="date"

                            className="form-control"

                            value={date}

                            onChange={(e) =>

                                setDate(e.target.value)

                            }

                        />

                    </div>


                    <div className="col-md-2">

                        <label>

                            Sort By

                        </label>

                        <select

                            className="form-control"

                            value={sort}

                            onChange={(e) =>

                                setSort(e.target.value)

                            }

                        >

                            <option value="date">

                                Date

                            </option>

                            <option value="name">

                                Name

                            </option>

                            <option value="employee_id">

                                Employee ID

                            </option>

                            <option value="time">

                                Time

                            </option>

                        </select>

                    </div>


                    <div className="col-md-2 d-flex align-items-end">

                        <button

                            className="btn btn-primary w-100"

                            onClick={loadAttendance}

                        >

                            Search

                        </button>

                    </div>

                </div>


                <div className="mt-3">

                    <button

                        className="btn btn-secondary"

                        onClick={clearFilters}

                    >

                        Clear Filters

                    </button>

                </div>


                <hr />


                <div className="row text-center">

                    <div className="col-md-4">

                        <div className="card bg-success text-white">

                            <div className="card-body">

                                <h5>

                                    Total Records

                                </h5>

                                <h2>

                                    {total}

                                </h2>

                            </div>

                        </div>

                    </div>

                </div>


                <hr />


                {

                    loading ?

                    <div className="text-center">

                        <h5>

                            Loading...

                        </h5>

                    </div>

                    :

                    <table className="table table-striped table-hover">

                        <thead className="table-dark">

                            <tr>

                                <th>ID</th>

                                <th>Name</th>

                                <th>Date</th>

                                <th>Time</th>

                                <th>Status</th>

                            </tr>

                        </thead>

                        <tbody>

                            {

                                records.map((record) => (

                                    <tr key={record.id}>

                                        <td>

                                            {record.employee_id}

                                        </td>

                                        <td>

                                            {record.name}

                                        </td>

                                        <td>

                                            {record.date}

                                        </td>

                                        <td>

                                            {record.time}

                                        </td>

                                        <td>

                                            <span className="badge bg-success">

                                                {record.status}

                                            </span>

                                        </td>

                                    </tr>

                                ))

                            }

                        </tbody>

                    </table>

                }

            </div>

        </div>

    );

}

export default ViewAttendance;