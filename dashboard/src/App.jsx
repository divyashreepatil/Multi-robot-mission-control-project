
import { useState, useEffect } from 'react'
import './App.css'

function App() {

  const stations = ['A', 'B', 'C', 'D', 'E', 'F']
  const getPosition = (station) => {
  const index = stations.indexOf(station)

  return {
    x: 12 + (index % 3) * 20,
    y: index < 3 ? 82 : 18
  }
}

  const [robots, setRobots] = useState([
    { id: 'Robot 1', x: 18, direction: 1 },
    { id: 'Robot 2', x: 82, direction: -1 }
  ])

  const [missions, setMissions] = useState([])
  const [pickup, setPickup] = useState('A')
  const [drop, setDrop] = useState('D')
  const [priority, setPriority] = useState('High')

  // Move robots in the map
  useEffect(() => {
    const timer = setInterval(() => {
      setRobots(oldRobots =>
        oldRobots.map(robot => {
          let x = robot.x + robot.direction * 0.3
          let direction = robot.direction

          if (x >= 88 || x <= 12) {
            direction = -direction
          }

          return { ...robot, x, direction }
        })
      )
    }, 100)

    return () => clearInterval(timer)
  }, [])

  // Create mission
  function createMission(e) {
    e.preventDefault()

    if (pickup === drop) {
      alert('Select different pickup and drop stations')
      return
    }

    const mission = {
      id: 'M' + (missions.length + 1),
      pickup,
      drop,
      priority,
      robot: robots[missions.length % 2].id,
      status: 'In Progress'
    }

    setMissions([mission, ...missions])
  }

  // Change mission status
  function changeStatus(id, status) {
    setMissions(missions.map(m =>
      m.id === id ? { ...m, status } : m
    ))
  }

  const active = missions.filter(m => m.status === 'In Progress').length
  const completed = missions.filter(m => m.status === 'Completed').length

  return (
    <div className="dashboard">

      <header className="header">
        <div>
          <h1>Warehouse Fleet Manager</h1>

          <p>Multi-Robot Mission Control Dashboard</p>
        </div>
        <span className="simulation-label">SIMULATION MODE</span>
      </header>

      {/* Statistics */}
      <section className="stats">
        <div className="stat-card">
          <span>Total Missions</span>
          <h2>{missions.length}</h2>
        </div>

        <div className="stat-card">
          <span>Active Missions</span>
          <h2>{active}</h2>
        </div>

        <div className="stat-card">
          <span>Completed Missions</span>
          <h2>{completed}</h2>
        </div>

        <div className="stat-card">
          <span>Robots</span>
          <h2>{robots.length}</h2>
        </div>
      </section>

      {/* Warehouse Map */}
      <section className="panel">
        <h2>Warehouse Map</h2>

        <div className="warehouse-map">
          {/* Planned paths */}
<svg className="planned-paths" viewBox="0 0 100 100"
     preserveAspectRatio="none">

  {missions
    .filter(m => m.status === 'In Progress')
    .map(m => {
      const start = getPosition(m.pickup)
      const end = getPosition(m.drop)

      return (
        <line
          key={m.id}
          x1={start.x}
          y1={start.y}
          x2={end.x}
          y2={end.y}
          stroke={m.robot === 'Robot 1' ? '#2563eb' : '#ea580c'}
          strokeWidth="0.8"
          strokeDasharray="2 1"
        />
      )
    })}

</svg>

          <div className="shelf shelf-one">SHELF 1</div>
          <div className="shelf shelf-two">SHELF 2</div>
          <div className="shelf shelf-three">SHELF 3</div>

          {stations.map((station, index) => (
            <div
              key={station}
              className="station"
              style={{
                left: `${12 + (index % 3) * 20}%`,
                top: index < 3 ? '82%' : '18%'
              }}
            >
              <span>{station}</span>
              <small>Station</small>
            </div>
          ))}

          {robots.map(robot => (
            <div
              key={robot.id}
              className="robot"
              style={{
                left: `${robot.x}%`,
                top: robot.id === 'Robot 1' ? '65%' : '35%'
              }}
            >
              <span>🤖</span>
              <span className="robot-arrow">
              {robot.direction === 1 ? '➡' : '⬅'}
              </span>
              <small>{robot.id}</small>
            </div>
          ))}

        </div>
      </section>

      {/* Create Mission */}
      <section className="panel">
        <h2>Create Mission</h2>

        <form className="mission-form" onSubmit={createMission}>

          <div className="form-group">
            <label>Pickup Station</label>
            <select value={pickup} onChange={e => setPickup(e.target.value)}>
              {stations.map(s => <option key={s}>{s}</option>)}
            </select>
          </div>

          <div className="form-group">
            <label>Drop Station</label>
            <select value={drop} onChange={e => setDrop(e.target.value)}>
              {stations.map(s => <option key={s}>{s}</option>)}
            </select>
          </div>

          <div className="form-group">
            <label>Priority</label>
            <select value={priority} onChange={e => setPriority(e.target.value)}>
              <option>High</option>
              <option>Medium</option>
              <option>Low</option>
            </select>
          </div>

          <button className="create-button">Create Mission</button>

        </form>
      </section>

      {/* Mission Table */}
      <section className="panel">
        <h2>Mission Management</h2>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Pickup</th>
                <th>Drop</th>
                <th>Priority</th>
                <th>Robot</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {missions.length === 0 ? (
                <tr>
                  <td colSpan="7" className="empty-message">
                    No missions created yet
                  </td>
                </tr>
              ) : (
                missions.map(m => (
                  <tr key={m.id}>
                    <td>{m.id}</td>
                    <td>{m.pickup}</td>
                    <td>{m.drop}</td>
                    <td>{m.priority}</td>
                    <td>{m.robot}</td>
                    <td>{m.status}</td>
                    <td>
                      {m.status === 'In Progress' && (
                        <>
                          <button
                            className="complete-button"
                            onClick={() => changeStatus(m.id, 'Completed')}
                          >
                            Complete
                          </button>

                          <button
                            className="cancel-button"
                            onClick={() => changeStatus(m.id, 'Cancelled')}
                          >
                            Cancel
                          </button>
                        </>
                      )}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </section>

      <footer>Warehouse Fleet Manager | Frontend Simulation</footer>

    </div>
  )
}

export default App
