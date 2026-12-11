
import streamlit as st

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ScienceLab",
    page_icon="🔭",
    layout="wide"
)


# ==========================================
# 2. DESIGN AND COLORS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #100E13;
    color: #F8F7DF;
}

.stApp,
.stApp p,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp label,
.stApp button,
.stApp [data-testid="stMarkdownContainer"] {
    font-family: Georgia, serif !important;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #F8F7DF !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.sciencelab-subtitle {
    color: #A9C9D0 !important;
    font-size: 17px;
}

.stButton > button {
    background-color: #F5F5D8 !important;
    color: #100E13 !important;
    border: 1px solid #A9C9D0 !important;
    border-radius: 12px !important;
    padding: 10px !important;
    width: 100%;
    font-family: Georgia, serif !important;
}

.stButton > button p,
.stButton > button span {
    color: #100E13 !important;
}

.stButton > button:hover {
    background-color: #F58B70 !important;
    border-color: #F58B70 !important;
}

.stButton > button:hover p,
.stButton > button:hover span {
    color: #100E13 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #100E13 !important;
    border: 1px solid #A9C9D0 !important;
    border-radius: 16px !important;
    padding: 16px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] p,
div[data-testid="stVerticalBlockBorderWrapper"] span {
    color: #F8F7DF !important;
}

hr {
    border-color: #A9C9D0 !important;
}

div[data-testid="stAlert"] {
    background-color: #F5F5D8 !important;
    border: 1px solid #E5E58B !important;
    border-radius: 12px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #100E13 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. INITIAL PAGE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "selected_lesson" not in st.session_state:
    st.session_state.selected_lesson = None

# ==========================================
# 4. HEADER
# ==========================================

st.markdown("""
<h1>ScienceLab</h1>
<p class="sciencelab-subtitle">
An Interactive Digital Science Learning Platform
</p>
""", unsafe_allow_html=True)


# ==========================================
# 5. TOP NAVIGATION
# ==========================================

pages = [
    "Dashboard",
    "Physics Lab",
    "Chemistry Lab",
    "Biology Lab",
    "Experiment Lab",
    "Science Challenges"
]

columns = st.columns(6)

for column, page in zip(columns, pages):
    with column:
        if st.button(page, key=f"nav_{page}"):
            st.session_state.page = page
            st.session_state.selected_lesson = None
            st.rerun()


st.divider()


# ==========================================
# 6. DASHBOARD
# ==========================================

if st.session_state.page == "Dashboard":

    st.title("Welcome to ScienceLab")

    st.write(
        "Explore scientific concepts, discover experiments, "
        "and learn through interactive activities."
    )

    st.subheader("Explore your laboratories")

    # FIRST ROW

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("Physics Lab")
            st.write(
                "Explore motion, forces, energy, and electricity."
            )
            if st.button("Explore Physics", key="physics_card"):
                st.session_state.page = "Physics Lab"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.subheader("Chemistry Lab")
            st.write(
                "Explore atoms, elements, molecules, and reactions."
            )
            if st.button("Explore Chemistry", key="chemistry_card"):
                st.session_state.page = "Chemistry Lab"
                st.rerun()

    with col3:
        with st.container(border=True):
            st.subheader("Biology Lab")
            st.write(
                "Discover cells, human body systems, and ecosystems."
            )
            if st.button("Explore Biology", key="biology_card"):
                st.session_state.page = "Biology Lab"
                st.rerun()

    # SECOND ROW

    col4, col5 = st.columns(2)

    with col4:
        with st.container(border=True):
            st.subheader("Experiment Lab")
            st.write(
                "Investigate variables, collect data, "
                "and analyze scientific results."
            )
            if st.button("Explore Experiments", key="experiment_card"):
                st.session_state.page = "Experiment Lab"
                st.rerun()

    with col5:
        with st.container(border=True):
            st.subheader("Science Challenges")
            st.write(
                "Test your knowledge through interactive quizzes, "
                "scientific problems, and knowledge assessments."
            )
            if st.button("Explore Challenges", key="challenges_card"):
                st.session_state.page = "Science Challenges"
                st.rerun()


# ==========================================
# 7. OTHER MODULE PAGES
# ==========================================

elif st.session_state.page == "Physics Lab":

    physics_lessons = [
        "Motion and Movement",
        "Force and Acceleration",
        "Energy and Its Transformations",
        "Basic Principles of Electricity"
    ]

    # SHOW PHYSICS LESSON CARDS
    if st.session_state.selected_lesson is None:

        st.title("Physics Lab")

        st.write(
            "Explore the fundamental principles of Physics."
        )

        st.divider()

        col1, col2 = st.columns(2)

        for index, lesson in enumerate(physics_lessons):

            current_col = col1 if index % 2 == 0 else col2

            with current_col:
                with st.container(border=True):

                    st.subheader(lesson)

                    st.write(
                        "Explore scientific concepts, formulas, "
                        "examples, and interactive activities."
                    )

                    if st.button(
                        "Explore Lesson →",
                        key=f"physics_lesson_{index}",
                        use_container_width=True
                    ):
                        st.session_state.selected_lesson = lesson
                        st.rerun()

  
    # SHOW INDIVIDUAL LESSON PAGE
    else:

        lesson = st.session_state.selected_lesson

        if st.button("← Back to Physics Lab"):
            st.session_state.selected_lesson = None
            st.rerun()

        st.divider()

        st.title(lesson)

        # ==========================================
        # LESSON 1: MOTION AND MOVEMENT
        # ==========================================

        if lesson == "Motion and Movement":

            # 1. INTRODUCTION
            st.header("1. Introduction: What is Motion?")

            st.write("""
            Motion is the change in an object's position over time
            relative to a chosen reference point.

            In Physics, the study of motion is called **kinematics**.
            It is a foundational branch of Physics because everything
            in the universe is constantly moving.

            Understanding motion allows scientists and engineers to
            predict future positions, design safe vehicles, launch
            satellites, and understand the physical world.
            """)

            st.divider()

            # 2. SCIENTIFIC THEORY
            st.header("2. Scientific Theory: Core Concepts")

            st.write("""
            To describe motion accurately, physicists use specific
            concepts that distinguish between measurements of size
            and measurements that also include direction.
            """)

            concepts = [
                (
                    "Reference Point",
                    "A fixed background object or location used to determine "
                    "if something is in motion. Example: a tree on the "
                    "sidewalk as a car drives past."
                ),
                (
                    "Position (x)",
                    "The exact location of an object relative to a reference point."
                ),
                (
                    "Distance (d)",
                    "The total length of the path traveled, regardless of "
                    "direction. It is a scalar quantity."
                ),
                (
                    "Displacement (Δx)",
                    "The straight-line change from an object's starting "
                    "position to its final position, including direction. "
                    "It is a vector quantity."
                ),
                (
                    "Time (t)",
                    "The duration over which a motion or event occurs."
                ),
                (
                    "Speed (s)",
                    "How fast an object moves, measured as distance traveled "
                    "per unit of time. It is a scalar quantity."
                ),
                (
                    "Velocity (v)",
                    "The rate of change of displacement over time. It includes "
                    "direction and is a vector quantity."
                ),
                (
                    "Acceleration (a)",
                    "The rate at which velocity changes over time. An object "
                    "can accelerate by speeding up, slowing down, or changing direction."
                )
            ]

            for concept, explanation in concepts:
                with st.expander(concept):
                    st.write(explanation)

            st.info(
                "Remember: Scalar quantities have magnitude only. "
                "Vector quantities have both magnitude and direction."
            )

            st.divider()

            # 3. KEY FORMULAS
            st.header("3. Key Formulas")

            st.subheader("Average Speed")

            st.latex(r"s_{avg} = \frac{d}{t}")

            st.write("Where:")

            st.markdown("""
            - **sₐᵥg:** Average speed (m/s)
            - **d:** Total distance (m)
            - **t:** Total time (s)
            """)

            st.subheader("Average Acceleration")

            st.latex(r"a_{avg} = \frac{v_f-v_i}{\Delta t}")

            st.write("Where:")

            st.markdown("""
            - **aₐᵥg:** Average acceleration (m/s²)
            - **vᶠ:** Final velocity (m/s)
            - **vᶦ:** Initial velocity (m/s)
            - **Δt:** Time interval (s)
            """)

            st.divider()

            # 4. WORKED EXAMPLES
            st.header("4. Worked Examples")

            with st.expander("Example 1: Calculating Average Speed"):

                st.write("""
                A sprinter runs 200 meters in 25 seconds.
                What is their average speed?
                """)

                st.write("Step 1: Identify the given values.")

                st.latex(r"d = 200\ m")
                st.latex(r"t = 25\ s")

                st.write("Step 2: Apply the average speed formula.")

                st.latex(r"s_{avg} = \frac{d}{t}")

                st.write("Step 3: Substitute the values.")

                st.latex(r"s_{avg} = \frac{200}{25}")

                st.success("Answer: 8 m/s")

            with st.expander("Example 2: Calculating Average Acceleration"):

                st.write("""
                A car accelerates from rest (0 m/s) to 24 m/s
                in 6 seconds. What is its average acceleration?
                """)

                st.write("Step 1: Identify the given values.")

                st.latex(r"v_i = 0\ m/s")
                st.latex(r"v_f = 24\ m/s")
                st.latex(r"\Delta t = 6\ s")

                st.write("Step 2: Apply the acceleration formula.")

                st.latex(r"a_{avg} = \frac{v_f-v_i}{\Delta t}")

                st.write("Step 3: Substitute the values.")

                st.latex(r"a_{avg} = \frac{24-0}{6}")

                st.success("Answer: 4 m/s²")

            st.divider()

            # 5. VISUAL LEARNING
            st.header("5. Visual Learning: Diagrams and Graphs")

            st.subheader("Diagram A: Distance vs. Displacement")

            st.write("""
            Imagine walking along a curved path from Point A to Point B.
            The actual path traveled is 15 meters, while the straight-line
            displacement is 10 meters East.
            """)

            st.code("""
                 Actual path = 15 m

              A  ~~~~~~~~~~~~~~~ B
               \\_______________→
                 Displacement = 10 m East
            """)

            st.info("""
            Takeaway: Distance measures the entire path traveled.
            Displacement measures the straight-line change from
            the starting point to the final point, including direction.
            """)

            st.subheader("Graph B: Position vs. Time")

            st.write("""
            The slope of a Position-Time graph represents the
            object's velocity.
            """)

            position_times = [0, 1, 2, 3, 4, 5]
            positions = [0, 2, 4, 6, 8, 10]

            st.line_chart(
                {
                    "Time (s)": position_times,
                    "Position (m)": positions
                },
                x="Time (s)",
                y="Position (m)"
            )

            st.caption(
                "A straight sloping line indicates constant velocity."
            )

            st.subheader("Graph C: Velocity vs. Time")

            st.write("""
            The slope of a Velocity-Time graph represents
            the object's acceleration.
            """)

            velocity_times = [0, 1, 2, 3, 4, 5]
            velocities = [0, 2, 4, 6, 8, 10]

            st.line_chart(
                {
                    "Time (s)": velocity_times,
                    "Velocity (m/s)": velocities
                },
                x="Time (s)",
                y="Velocity (m/s)"
            )

            st.caption(
                "An upward sloping line indicates positive acceleration."
            )

            st.divider()

            # 6. INTERACTIVE LABORATORY
            st.header("6. Interactive Laboratory: Motion Simulator")

            st.write("""
            Experiment with motion by changing the initial position,
            velocity, acceleration, and simulation time.

            Observe how each variable affects the object's position
            and velocity.
            """)

            st.subheader("Adjust the Variables")

            initial_position = st.slider(
                "Initial Position (m)",
                min_value=-10,
                max_value=10,
                value=0,
                step=1,
                key="motion_x0"
            )

            initial_velocity = st.slider(
                "Initial Velocity (m/s)",
                min_value=-10,
                max_value=10,
                value=2,
                step=1,
                key="motion_v0"
            )

            acceleration = st.slider(
                "Acceleration (m/s²)",
                min_value=-5.0,
                max_value=5.0,
                value=0.0,
                step=0.5,
                key="motion_acceleration"
            )

            duration = st.slider(
                "Simulation Time (seconds)",
                min_value=1,
                max_value=10,
                value=5,
                step=1,
                key="motion_duration"
            )

            # Calculate motion using constant acceleration
            simulation_times = [
                step / 2 for step in range(duration * 2 + 1)
            ]

            simulated_positions = [
                initial_position
                + initial_velocity * t
                + 0.5 * acceleration * t**2
                for t in simulation_times
            ]

            simulated_velocities = [
                initial_velocity + acceleration * t
                for t in simulation_times
            ]

            final_position = simulated_positions[-1]
            final_velocity = simulated_velocities[-1]

            st.divider()

            st.subheader("Simulation Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Final Position",
                f"{final_position:.2f} m"
            )

            col2.metric(
                "Final Velocity",
                f"{final_velocity:.2f} m/s"
            )

            col3.metric(
                "Acceleration",
                f"{acceleration:.2f} m/s²"
            )

            st.subheader("Position-Time Graph")

            st.line_chart(
                {
                    "Time (s)": simulation_times,
                    "Position (m)": simulated_positions
                },
                x="Time (s)",
                y="Position (m)"
            )

            st.subheader("Velocity-Time Graph")

            st.line_chart(
                {
                    "Time (s)": simulation_times,
                    "Velocity (m/s)": simulated_velocities
                },
                x="Time (s)",
                y="Velocity (m/s)"
            )

            st.success(
                "Change the variables above to observe how motion changes."
            )

            st.divider()

            # 7. KNOWLEDGE CHECK
            st.header("7. Knowledge Check")

            st.write("""
            Test your understanding of motion, scientific concepts,
            graphs, and calculations.
            """)

            st.subheader("Part A: Definitions and Concepts")

            q1 = st.radio(
                "1. True or False: If you run one full lap around a "
                "400-meter circular track and stop exactly where you "
                "started, your distance is 400 m and your displacement is 0 m.",
                [
                    "Select an answer",
                    "True",
                    "False"
                ],
                key="motion_q1"
            )

            if q1 != "Select an answer":
                if q1 == "True":
                    st.success("Correct! Distance is 400 m, while displacement is 0 m.")
                else:
                    st.error("Not quite. Remember that the starting and ending positions are identical.")

            q2 = st.radio(
                "2. Which scenario describes an object that is accelerating?",
                [
                    "Select an answer",
                    "A) A car driving straight at a steady 60 km/h.",
                    "B) A bicycle turning a corner at a constant speed of 10 m/s.",
                    "C) A book resting motionless on a table."
                ],
                key="motion_q2"
            )

            if q2 != "Select an answer":
                if q2.startswith("B"):
                    st.success("Correct! A change in direction is also acceleration.")
                else:
                    st.error("Try again. Acceleration includes changes in direction, not only speed.")

            st.divider()

            st.subheader("Part B: Reading Graphs")

            q3 = st.radio(
                "3. On a Position-Time graph, what does a completely "
                "flat, horizontal line indicate?",
                [
                    "Select an answer",
                    "The object is accelerating.",
                    "The object is at rest.",
                    "The object is moving faster."
                ],
                key="motion_q3"
            )

            if q3 != "Select an answer":
                if q3 == "The object is at rest.":
                    st.success("Correct! Its position does not change over time.")
                else:
                    st.error("Incorrect. A horizontal position-time line means position stays constant.")

            q4 = st.radio(
                "4. On a Velocity-Time graph, what does a line "
                "sloping downward toward the time axis indicate, "
                "assuming the velocity is positive?",
                [
                    "Select an answer",
                    "The object is speeding up.",
                    "The object is slowing down.",
                    "The object is at rest the entire time."
                ],
                key="motion_q4"
            )

            if q4 != "Select an answer":
                if q4 == "The object is slowing down.":
                    st.success("Correct! Its positive velocity is decreasing.")
                else:
                    st.error("Not quite. A downward slope toward zero means its speed is decreasing.")

            st.divider()

            st.subheader("Part C: Calculations")

            q5 = st.number_input(
                "5. A sprinter runs 200 meters in 25 seconds. "
                "Calculate their average speed (m/s).",
                min_value=0.0,
                max_value=1000.0,
                value=0.0,
                step=0.5,
                key="motion_q5"
            )

            if st.button("Check Speed Answer", key="check_motion_speed"):
                if abs(q5 - 8.0) < 0.01:
                    st.success("Correct! 200 ÷ 25 = 8 m/s.")
                else:
                    st.error("Try again. Use average speed = distance ÷ time.")

            q6 = st.number_input(
                "6. A car accelerates from rest (0 m/s) to 24 m/s "
                "in 6 seconds. Calculate its average acceleration (m/s²).",
                min_value=-1000.0,
                max_value=1000.0,
                value=0.0,
                step=0.5,
                key="motion_q6"
            )

            if st.button("Check Acceleration Answer", key="check_motion_acceleration"):
                if abs(q6 - 4.0) < 0.01:
                    st.success("Correct! (24 - 0) ÷ 6 = 4 m/s².")
                else:
                    st.error("Try again. Use (final velocity - initial velocity) ÷ time.")

            st.divider()

            st.success(
                "You have reached the end of Motion and Movement!"
            )

       
        elif lesson == "Force and Acceleration":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.header("1. Introduction: How Force Affects Movement")

            st.write("""
            A force is a push or pull that can change an object's
            motion. Force is measured in Newtons (N) and is a
            vector quantity, meaning it has both magnitude and direction.

            An object at rest remains at rest, and an object moving
            at constant velocity continues moving in a straight line
            unless acted upon by an unbalanced force.

            Forces can cause acceleration, which means a change in
            an object's speed, direction, or both.
            """)

            st.info(
                "Important: A force does not always make an object move. "
                "Balanced forces can cancel each other out."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.header("2. Scientific Theory: Core Concepts")

            concepts = [
                (
                    "Force (F)",
                    "A push or pull that can change an object's motion. "
                    "It is measured in Newtons (N) and is a vector quantity."
                ),
                (
                    "Mass (m)",
                    "The amount of matter in an object, measured in kilograms (kg). "
                    "Mass remains constant regardless of location."
                ),
                (
                    "Inertia",
                    "The tendency of an object to resist changes in its state "
                    "of motion. Objects with greater mass have greater inertia."
                ),
                (
                    "Gravity (Fg)",
                    "The attractive force between objects with mass. "
                    "Near Earth's surface, gravitational acceleration is "
                    "approximately 9.8 m/s² downward."
                ),
                (
                    "Friction (Ff)",
                    "A contact force that opposes relative motion or attempted "
                    "motion between surfaces in contact."
                ),
                (
                    "Net Force (Fnet)",
                    "The overall force acting on an object after all individual "
                    "forces are combined, taking direction into account."
                )
            ]

            for concept, explanation in concepts:
                with st.expander(concept):
                    st.write(explanation)

            st.subheader("Newton's Three Laws of Motion")

            with st.expander("First Law: Law of Inertia"):
                st.write("""
                An object remains at rest or continues moving at constant
                velocity in a straight line unless acted upon by a
                non-zero net force.
                """)
                st.write(
                    "Example: Passengers move forward when a bus suddenly brakes."
                )

            with st.expander("Second Law: Law of Acceleration"):
                st.write("""
                An object's acceleration is directly proportional to
                the net force acting on it and inversely proportional
                to its mass.
                """)
                st.latex(r"F_{net}=m \cdot a")

            with st.expander("Third Law: Action and Reaction"):
                st.write("""
                For every action force, there is an equal and opposite
                reaction force acting on the other interacting object.
                """)
                st.write(
                    "Example: A swimmer pushes backward against a pool wall, "
                    "and the wall pushes the swimmer forward."
                )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS
            # ==========================================

            st.header("3. Key Formulas and Calculations")

            st.subheader("Newton's Second Law")

            st.latex(r"F_{net}=m \cdot a")

            st.write("The formula can be rearranged to calculate different variables.")

            formula_col1, formula_col2 = st.columns(2)

            with formula_col1:
                st.markdown("**Calculate Net Force**")
                st.latex(r"F_{net}=m \cdot a")

                st.markdown("**Calculate Acceleration**")
                st.latex(r"a=\frac{F_{net}}{m}")

            with formula_col2:
                st.markdown("**Calculate Mass**")
                st.latex(r"m=\frac{F_{net}}{a}")

                st.markdown("**Calculate Weight**")
                st.latex(r"F_g=m \cdot g")

            st.markdown("""
            | Variable | Meaning | SI Unit |
            |---|---|---|
            | Fnet | Net force | Newton (N) |
            | m | Mass | Kilogram (kg) |
            | a | Acceleration | m/s² |
            | Fg | Gravitational force (weight) | Newton (N) |
            | g | Gravitational acceleration | 9.8 m/s² |
            """)

            st.divider()

            # ==========================================
            # 4. WORKED EXAMPLE
            # ==========================================

            st.header("4. Worked Example")

            st.subheader("Calculating Acceleration with Friction")

            st.write("""
            A 15 kg cart is pushed to the right with a force of 50 N.
            Friction pushes to the left with a force of 20 N.

            What is the cart's acceleration?
            """)

            with st.expander("Step 1: Find the Net Force"):
                st.latex(r"F_{net}=50-20")
                st.success("Net force = 30 N to the right.")

            with st.expander("Step 2: Apply Newton's Second Law"):
                st.latex(r"a=\frac{F_{net}}{m}")
                st.latex(r"a=\frac{30}{15}")
                st.success("Acceleration = 2 m/s² to the right.")

            st.divider()

            # ==========================================
            # 5. VISUAL LEARNING
            # ==========================================

            st.header("5. Visual Learning: Free-Body Diagrams")

            st.write("""
            A Free-Body Diagram (FBD) shows all the forces acting
            on a single object.

            - Arrow direction represents the direction of a force.
            - Arrow length represents its relative magnitude.
            """)

            st.subheader("Balanced Forces")

            st.write("""
            Example: A book resting on a table. Gravity pulls downward,
            while the table exerts an equal upward normal force.
            """)

            st.code("""
                  ↑ Normal Force = 10 N
                  |
                [ BOOK ]
                  |
                  ↓ Gravity = 10 N

              Net Force = 0 N
              Acceleration = 0 m/s²
            """)

            st.success(
                "Balanced forces produce zero acceleration. "
                "The object may remain at rest or continue moving "
                "at constant velocity."
            )

            st.subheader("Unbalanced Forces")

            st.write("""
            Example: A cart experiences a larger force to the right
            than the opposing force to the left.
            """)

            st.code("""
                  ← 20 N     [ CART ]     → 50 N

                  Net Force = 30 N →
            """)

            st.info(
                "Unbalanced forces produce acceleration in the direction "
                "of the net force."
            )

            st.divider()

            # ==========================================
            # 6. INTERACTIVE LABORATORY
            # ==========================================

            st.header("6. Interactive Laboratory: Force Simulator")

            st.write("""
            Investigate Newton's Second Law by changing the mass,
            applied force, and friction.

            Observe how these variables affect net force and acceleration.
            """)

            st.subheader("Adjust the Variables")

            mass = st.slider(
                "Object Mass (kg)",
                min_value=1,
                max_value=100,
                value=50,
                key="force_mass"
            )

            applied_force = st.slider(
                "Applied Force (N)",
                min_value=0,
                max_value=500,
                value=100,
                step=10,
                key="force_applied"
            )

            friction = st.slider(
                "Friction Force (N)",
                min_value=0,
                max_value=300,
                value=0,
                step=10,
                key="force_friction"
            )

            # Calculate net force and acceleration.
            # Positive direction is to the right.
            net_force = applied_force - friction
            acceleration = net_force / mass

            st.divider()

            st.subheader("Simulation Results")

            result_col1, result_col2, result_col3 = st.columns(3)

            result_col1.metric(
                "Net Force",
                f"{net_force} N"
            )

            result_col2.metric(
                "Acceleration",
                f"{acceleration:.2f} m/s²"
            )

            result_col3.metric(
                "Mass",
                f"{mass} kg"
            )

            st.subheader("Force Diagram")

            st.write(
                f"Applied force: {applied_force} N to the right."
            )

            st.write(
                f"Friction force: {friction} N to the left."
            )

            st.write(
                f"Net force: {net_force} N."
            )

            if net_force > 0:
                st.success(
                    "The net force points to the right. "
                    "The object accelerates to the right."
                )

            elif net_force < 0:
                st.warning(
                    "The net force points to the left. "
                    "The object accelerates to the left."
                )

            else:
                st.info(
                    "The forces are balanced. "
                    "Acceleration is zero."
                )

            st.subheader("Experiment Challenges")

            st.markdown("""
            **Challenge 1: Force**

            Keep mass constant and double the applied force.
            What happens to acceleration?

            **Challenge 2: Mass**

            Keep the applied force constant and double the mass.
            What happens to acceleration?

            **Challenge 3: Friction**

            Increase friction while keeping the applied force constant.
            Observe how the net force changes.
            """)

            st.divider()

            # ==========================================
            # 7. KNOWLEDGE CHECK
            # ==========================================

            st.header("7. Knowledge Check")

            st.write("""
            Test your understanding of forces, Newton's Laws,
            balanced forces, and acceleration.
            """)

            st.subheader("Question 1: Inertia")

            q1 = st.radio(
                "Why do passengers tend to move forward when a moving "
                "bus suddenly brakes?",
                [
                    "Select an answer",
                    "Their bodies tend to maintain their previous motion.",
                    "Gravity suddenly becomes stronger.",
                    "The bus creates a new forward force."
                ],
                key="force_q1"
            )

            if q1 != "Select an answer":
                if q1.startswith("Their bodies"):
                    st.success(
                        "Correct! Newton's First Law explains this through inertia."
                    )
                else:
                    st.error(
                        "Try again. Think about Newton's First Law."
                    )

            st.divider()

            st.subheader("Question 2: Balanced and Unbalanced Forces")

            q2 = st.radio(
                "A skydiver falls at a constant terminal velocity of "
                "55 m/s because downward gravity equals upward air "
                "resistance. What is the net force?",
                [
                    "Select an answer",
                    "Balanced forces, 0 N net force.",
                    "Unbalanced forces, downward net force.",
                    "Unbalanced forces, upward net force."
                ],
                key="force_q2"
            )

            if q2 != "Select an answer":
                if q2.startswith("Balanced"):
                    st.success(
                        "Correct! Equal opposing forces produce zero net force."
                    )
                else:
                    st.error(
                        "Incorrect. Constant velocity means zero acceleration "
                        "and zero net force."
                    )

            q3 = st.radio(
                "What is the skydiver's acceleration at terminal velocity?",
                [
                    "Select an answer",
                    "9.8 m/s² downward.",
                    "0 m/s².",
                    "55 m/s² downward."
                ],
                key="force_q3"
            )

            if q3 != "Select an answer":
                if q3 == "0 m/s².":
                    st.success(
                        "Correct! Constant velocity means zero acceleration."
                    )
                else:
                    st.error(
                        "Try again. Acceleration is the rate of change of velocity."
                    )

            st.divider()

            st.subheader("Question 3: Newton's Second Law")

            q4 = st.number_input(
                "A soccer ball has a mass of 0.45 kg and accelerates "
                "at 20 m/s². Calculate the net force (N).",
                min_value=0.0,
                max_value=1000.0,
                value=0.0,
                step=0.5,
                key="force_q4"
            )

            if st.button("Check Force Answer", key="check_force_answer"):
                if abs(q4 - 9.0) < 0.01:
                    st.success(
                        "Correct! F = 0.45 × 20 = 9 N."
                    )
                else:
                    st.error(
                        "Try again. Use Fnet = mass × acceleration."
                    )

            st.divider()

            st.subheader("Question 4: Newton's Third Law")

            q5 = st.radio(
                "A swimmer pushes backward against a pool wall "
                "with a force of 80 N. What force does the wall "
                "exert on the swimmer?",
                [
                    "Select an answer",
                    "80 N backward.",
                    "80 N forward.",
                    "40 N forward."
                ],
                key="force_q5"
            )

            if q5 != "Select an answer":
                if q5 == "80 N forward.":
                    st.success(
                        "Correct! The reaction force has equal magnitude "
                        "and opposite direction."
                    )
                else:
                    st.error(
                        "Remember Newton's Third Law: equal and opposite forces."
                    )

            st.divider()

            st.success(
                "You have completed Force and Acceleration!"
            )

        
        elif lesson == "Energy and Its Transformations":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.header("1. Introduction: What is Energy?")

            st.write("""
            Energy is the capacity to do work or cause change.
            It is measured in joules (J).

            Energy powers everything from moving cars and beating
            hearts to lighting homes and operating electronic devices.

            Energy can exist in different forms and can be transformed
            from one form into another.
            """)

            st.info(
                "Energy is essential to understanding motion, electricity, "
                "technology, and the natural world."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.header("2. Scientific Theory: Forms and Conservation of Energy")

            energy_forms = [
                (
                    "Kinetic Energy",
                    "The energy of motion. It is found in moving objects, "
                    "flowing water, and wind."
                ),
                (
                    "Potential Energy",
                    "Stored energy due to an object's position or state, "
                    "such as height above the ground or a stretched spring."
                ),
                (
                    "Thermal Energy",
                    "Internal energy associated with the motion and "
                    "interactions of microscopic particles."
                ),
                (
                    "Chemical Energy",
                    "Energy stored in chemical bonds, found in food, "
                    "batteries, and fuels."
                ),
                (
                    "Electrical Energy",
                    "Energy associated with electric charges and their "
                    "movement through electrical systems."
                ),
                (
                    "Mechanical Energy",
                    "The sum of kinetic energy and potential energy "
                    "in a mechanical system."
                )
            ]

            for form, explanation in energy_forms:
                with st.expander(form):
                    st.write(explanation)

            st.subheader("Law of Conservation of Energy")

            st.write("""
            Energy cannot be created or destroyed. It can only be
            transformed from one form into another or transferred
            between objects.

            In an isolated system, the total amount of energy remains
            constant. Friction can transform mechanical energy into
            thermal energy and sound.
            """)

            st.latex(
                r"E_{\text{initial}}=E_{\text{final}}"
            )

            st.info(
                "Energy changes form, but the total energy of an "
                "isolated system remains constant."
            )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS
            # ==========================================

            st.header("3. Key Formulas")

            st.subheader("Kinetic Energy")

            st.latex(
                r"K=\frac{1}{2}mv^2"
            )

            st.markdown("""
            - **K:** Kinetic energy (J)
            - **m:** Mass (kg)
            - **v:** Speed (m/s)
            """)

            st.subheader("Gravitational Potential Energy")

            st.latex(
                r"U_g=mgh"
            )

            st.markdown("""
            - **Ug:** Gravitational potential energy (J)
            - **m:** Mass (kg)
            - **g:** Gravitational acceleration (9.8 m/s²)
            - **h:** Height above the reference level (m)
            """)

            st.subheader("Mechanical Energy")

            st.latex(
                r"E_{\text{mechanical}}=K+U_g"
            )

            st.write("""
            When there is no energy loss from the mechanical system,
            total mechanical energy remains constant.
            """)

            st.divider()

            # ==========================================
            # 4. WORKED EXAMPLES
            # ==========================================

            st.header("4. Worked Examples")

            with st.expander("Example 1: Gravitational Potential Energy"):

                st.write("""
                A 2.0 kg object is held 5.0 meters above the ground.
                Calculate its gravitational potential energy.
                """)

                st.write("Step 1: Identify the given values.")

                st.latex(r"m=2.0\ kg")
                st.latex(r"g=9.8\ m/s^2")
                st.latex(r"h=5.0\ m")

                st.write("Step 2: Apply the formula.")

                st.latex(r"U_g=mgh")

                st.write("Step 3: Substitute the values.")

                st.latex(
                    r"U_g=2.0\times9.8\times5.0"
                )

                st.success("Answer: 98 J")

            with st.expander("Example 2: Kinetic Energy"):

                st.write("""
                A 2.0 kg object moves at 7.0 m/s.
                Calculate its kinetic energy.
                """)

                st.latex(
                    r"K=\frac{1}{2}mv^2"
                )

                st.latex(
                    r"K=\frac{1}{2}(2.0)(7.0)^2"
                )

                st.success("Answer: 49 J")

            with st.expander("Example 3: Energy Transformation During a Fall"):

                st.write("""
                A 2.0 kg object falls from a height of 5.0 meters.
                Assume it starts from rest and air resistance is negligible.

                Calculate its kinetic energy and speed at a height
                of 2.5 meters.
                """)

                st.write("Step 1: Calculate the initial mechanical energy.")

                st.latex(
                    r"E=2.0\times9.8\times5.0=98\ J"
                )

                st.write(
                    "Step 2: Calculate the potential energy at 2.5 meters."
                )

                st.latex(
                    r"U_g=2.0\times9.8\times2.5=49\ J"
                )

                st.write(
                    "Step 3: Calculate the kinetic energy."
                )

                st.latex(
                    r"K=98-49=49\ J"
                )

                st.write("Step 4: Calculate the speed.")

                st.latex(
                    r"v=\sqrt{\frac{2K}{m}}"
                )

                st.latex(
                    r"v=\sqrt{\frac{2(49)}{2.0}}=7.0\ m/s"
                )

                st.success(
                    "Answer: Kinetic energy = 49 J and speed = 7.0 m/s."
                )

            st.divider()

            # ==========================================
            # 5. VISUAL LEARNING
            # ==========================================

            st.header("5. Visual Learning: How Energy Transforms")

            st.write("""
            Energy transformations describe how energy changes
            from one form into another.
            """)

            with st.expander("Example A: Falling Object or Roller Coaster"):

                st.write("""
                At the top, the object has gravitational potential energy.
                As it falls, potential energy decreases and kinetic
                energy increases.

                Some mechanical energy may also transform into thermal
                energy and sound because of friction and air resistance.
                """)

                st.code("""
                Gravitational Potential Energy
                            |
                            v
                      Kinetic Energy
                            |
                            v
                 Thermal Energy + Sound
                """)

            with st.expander("Example B: Battery-Powered Flashlight"):

                st.write("""
                A flashlight transforms the chemical energy stored
                in its battery into electrical energy, which is then
                transformed into light and thermal energy.
                """)

                st.code("""
                Chemical Energy
                       |
                       v
                Electrical Energy
                       |
                       v
                 Light + Thermal Energy
                """)

            with st.expander("Example C: Hydroelectric Dam"):

                st.write("""
                Water stored at a height has gravitational potential
                energy. As it moves downward, this becomes kinetic
                energy, which helps turn a turbine connected to
                an electrical generator.
                """)

                st.code("""
                Gravitational Potential Energy
                            |
                            v
                    Kinetic Energy
                            |
                            v
                    Mechanical Energy
                            |
                            v
                    Electrical Energy
                """)

            st.subheader("Energy Transformation During a Fall")

            st.write("""
            Consider a 2 kg object falling from a height of 5 meters.

            With negligible air resistance, its total mechanical
            energy remains 98 J.
            """)

            energy_heights = [5.0, 3.75, 2.5, 1.25, 0.0]

            potential_values = [
                2.0 * 9.8 * h for h in energy_heights
            ]

            kinetic_values = [
                98.0 - potential for potential in potential_values
            ]

            st.markdown("""
            | Height | Potential Energy | Kinetic Energy |
            |---|---:|---:|
            | 5.0 m | 98 J | 0 J |
            | 3.75 m | 73.5 J | 24.5 J |
            | 2.5 m | 49 J | 49 J |
            | 1.25 m | 24.5 J | 73.5 J |
            | 0 m | 0 J | 98 J |
            """)

            st.line_chart(
                {
                    "Potential Energy (J)": potential_values,
                    "Kinetic Energy (J)": kinetic_values
                },
                x_label="Position during the fall",
                y_label="Energy (J)"
            )

            st.caption(
                "The total mechanical energy stays constant "
                "while potential energy changes into kinetic energy."
            )

            st.divider()

            # ==========================================
            # 6. INTERACTIVE LABORATORY
            # ==========================================

            st.header("6. Interactive Laboratory: Energy Simulator")

            st.write("""
            Experiment with gravitational potential energy,
            kinetic energy, and thermal energy.

            Change the mass, initial height, current height,
            and friction to observe how energy is distributed.
            """)

            st.subheader("Adjust the Variables")

            energy_mass = st.slider(
                "Object Mass (kg)",
                min_value=1,
                max_value=20,
                value=2,
                key="energy_mass"
            )

            initial_height = st.slider(
                "Initial Height (m)",
                min_value=1,
                max_value=20,
                value=5,
                key="energy_initial_height"
            )

            current_height = st.slider(
                "Current Height (m)",
                min_value=0.0,
                max_value=20.0,
                value=2.5,
                step=0.5,
                key="energy_current_height"
            )

            friction_percent = st.slider(
                "Energy Transformed by Friction (%)",
                min_value=0,
                max_value=50,
                value=0,
                step=5,
                key="energy_friction"
            )

            g = 9.8

            # Ensure current height does not exceed initial height
            if current_height > initial_height:
                current_height = float(initial_height)

            total_energy = energy_mass * g * initial_height

            potential_energy = energy_mass * g * current_height

            energy_released = total_energy - potential_energy

            thermal_energy = (
                energy_released * friction_percent / 100
            )

            kinetic_energy = energy_released - thermal_energy

            # Calculate speed from kinetic energy
            speed = (
                (2 * kinetic_energy / energy_mass) ** 0.5
            )

            st.divider()

            st.subheader("Simulation Results")

            energy_col1, energy_col2 = st.columns(2)

            with energy_col1:
                st.metric(
                    "Potential Energy",
                    f"{potential_energy:.2f} J"
                )

                st.metric(
                    "Kinetic Energy",
                    f"{kinetic_energy:.2f} J"
                )

            with energy_col2:
                st.metric(
                    "Thermal Energy",
                    f"{thermal_energy:.2f} J"
                )

                st.metric(
                    "Object Speed",
                    f"{speed:.2f} m/s"
                )

            st.subheader("Energy Distribution")

            st.bar_chart(
                {
                    "Energy (J)": [
                        potential_energy,
                        kinetic_energy,
                        thermal_energy
                    ]
                },
                x_label="Energy Type"
            )

            st.write(
                f"Total Energy: {total_energy:.2f} J"
            )

            st.write(
                f"Energy accounted for: "
                f"{potential_energy + kinetic_energy + thermal_energy:.2f} J"
            )

            st.success(
                "Change the variables to observe how energy "
                "transforms while total energy is conserved."
            )

            st.divider()

            # ==========================================
            # 7. KNOWLEDGE CHECK
            # ==========================================

            st.header("7. Knowledge Check")

            st.write("""
            Test your understanding of energy forms,
            energy transformations, and conservation of energy.
            """)

            st.subheader("Question 1: Forms of Energy")

            q1 = st.radio(
                "Which form of energy is stored in a charged battery "
                "before a device is turned on?",
                [
                    "Select an answer",
                    "Kinetic energy",
                    "Chemical energy",
                    "Thermal energy"
                ],
                key="energy_q1"
            )

            if q1 != "Select an answer":
                if q1 == "Chemical energy":
                    st.success(
                        "Correct! Batteries store energy chemically."
                    )
                else:
                    st.error(
                        "Try again. Think about the energy stored in chemical bonds."
                    )

            st.divider()

            st.subheader("Question 2: Energy Transformations")

            q2 = st.radio(
                "When you rub your hands together quickly on a cold day, "
                "what is the main energy transformation?",
                [
                    "Select an answer",
                    "Thermal energy → Chemical energy",
                    "Kinetic energy → Thermal energy",
                    "Electrical energy → Light energy"
                ],
                key="energy_q2"
            )

            if q2 != "Select an answer":
                if q2.startswith("Kinetic"):
                    st.success(
                        "Correct! Friction transforms mechanical energy "
                        "into thermal energy."
                    )
                else:
                    st.error(
                        "Not quite. Consider the motion of your hands "
                        "and the heat produced by friction."
                    )

            st.divider()

            st.subheader("Question 3: Gravitational Potential Energy")

            q3 = st.number_input(
                "A 2.0 kg object is held 5.0 meters above the ground. "
                "Calculate its gravitational potential energy (J). "
                "Use g = 9.8 m/s².",
                min_value=0.0,
                max_value=10000.0,
                value=0.0,
                step=1.0,
                key="energy_q3"
            )

            if st.button(
                "Check Potential Energy Answer",
                key="check_energy_potential"
            ):
                if abs(q3 - 98.0) < 0.01:
                    st.success(
                        "Correct! Ug = 2 × 9.8 × 5 = 98 J."
                    )
                else:
                    st.error(
                        "Try again. Use Ug = m × g × h."
                    )

            st.divider()

            st.subheader("Question 4: Conservation of Energy")

            q4 = st.number_input(
                "If the object from Question 3 falls to a height "
                "of 2.5 meters with negligible air resistance, "
                "what is its speed (m/s)?",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.5,
                key="energy_q4"
            )

            if st.button(
                "Check Speed Answer",
                key="check_energy_speed"
            ):
                if abs(q4 - 7.0) < 0.01:
                    st.success(
                        "Correct! Its kinetic energy is 49 J, "
                        "giving a speed of 7.0 m/s."
                    )
                else:
                    st.error(
                        "Try again. First find kinetic energy using "
                        "98 J - 49 J, then use K = ½mv²."
                    )

            st.divider()

            st.success(
                "You have completed Energy and Its Transformations!"
            )

      
        elif lesson == "Basic Principles of Electricity":

            # 1. INTRODUCTION
            st.header("1. Introduction: Electricity in Everyday Life")

            st.write("""
            Electricity is a form of energy resulting from the existence
            and movement of charged particles, such as electrons and protons.

            It plays an important role in everyday life and modern technology.
            """)

            st.markdown("""
            **Everyday applications:**

            - **Lighting and Heating:** LED bulbs, electric stoves, and water heaters.
            - **Communication and Computing:** Smartphones, Wi-Fi routers, and computers.
            - **Transportation and Industry:** Electric trains, electric vehicles,
              and factory machinery.
            """)

            st.divider()

            # 2. CORE THEORY
            st.header("2. Core Theory")

            with st.expander("Electric Charge (q)", expanded=True):
                st.write("""
                Electric charge is a fundamental property of matter.
                It is measured in Coulombs (C).

                - Protons have a positive (+) charge.
                - Electrons have a negative (-) charge.
                - Like charges repel each other.
                - Opposite charges attract each other.
                """)

            with st.expander("Electric Current (I)"):
                st.write("""
                Electric current is the rate at which electric charge flows
                through a conductor. It is measured in Amperes (A).
                """)

            with st.expander("Voltage (V)"):
                st.write("""
                Voltage is the electrical potential difference between two
                points. It provides the push that drives electric charge
                through a circuit. It is measured in Volts (V).
                """)

            with st.expander("Resistance (R)"):
                st.write("""
                Resistance is the opposition a material offers to the flow
                of electric current. It is measured in Ohms (Ω).
                """)

            with st.expander("Conductors and Insulators"):
                st.markdown("""
                **Conductors** allow electric charge to flow easily.

                Examples: copper, aluminum, gold, and water containing ions.

                **Insulators** resist the movement of electric charge.

                Examples: rubber, glass, plastic, and dry wood.
                """)

            with st.expander("Electric Circuits"):
                st.write("""
                An electric circuit is a closed, continuous path that allows
                current to travel from a power source, through a load such
                as a light bulb, and back to the source.

                - **Closed circuit:** The path is complete, so current can flow.
                - **Open circuit:** The path is broken, so current stops flowing.
                """)

            st.divider()

            # 3. KEY FORMULAS
            st.header("3. Key Formulas")

            st.subheader("Ohm's Law")
            st.latex(r"V = I \cdot R")

            st.markdown("""
            - V = Voltage, measured in Volts (V)
            - I = Current, measured in Amperes (A)
            - R = Resistance, measured in Ohms (Ω)
            """)

            st.subheader("Electrical Power")
            st.latex(r"P = V \cdot I")

            st.markdown("""
            - P = Electrical power, measured in Watts (W)
            - V = Voltage, measured in Volts (V)
            - I = Current, measured in Amperes (A)
            """)

            st.info(
                "Remember: Ohm's Law helps calculate current, voltage, "
                "or resistance. The power formula calculates how quickly "
                "electrical energy is transferred."
            )

            st.divider()

            # 4. WORKED EXAMPLES
            st.header("4. Worked Examples")

            with st.expander("Example 1: Calculating Electric Current", expanded=True):
                st.write("""
                A 10 V battery is connected to a circuit with a resistance
                of 5 Ω. Calculate the current.
                """)
                st.latex(r"I = \frac{V}{R}")
                st.latex(r"I = \frac{10}{5} = 2\ A")
                st.success("Answer: The current is 2 Amperes.")

            with st.expander("Example 2: Calculating Electrical Power"):
                st.write("""
                A device operates at 12 V and carries a current of 3 A.
                Calculate its electrical power.
                """)
                st.latex(r"P = V \cdot I")
                st.latex(r"P = 12 \cdot 3 = 36\ W")
                st.success("Answer: The electrical power is 36 Watts.")

            with st.expander("Example 3: Understanding Resistance"):
                st.write("""
                A circuit has a voltage of 20 V and a current of 4 A.
                Calculate its resistance.
                """)
                st.latex(r"R = \frac{V}{I}")
                st.latex(r"R = \frac{20}{4} = 5\ \Omega")
                st.success("Answer: The resistance is 5 Ohms.")

            st.divider()

            # 5. VISUAL LEARNING
            st.header("5. Visual Learning: Standard Circuit Symbols")

            st.write("""
            Engineers use standard symbols in circuit diagrams to represent
            electrical components. These symbols make circuit designs
            easier to read and understand.
            """)

            st.subheader("Basic Circuit Symbols")

            st.code("""
            Battery:          + | | -

            Connecting wire:  ----------------

            Resistor:         ----/\\/\\/\\----

            Lamp:             ----( X )----

            Open switch:      ----o/  o----

            Closed switch:    ----o---o----
            """, language="text")

            st.caption(
                "Simplified text representations of common circuit symbols."
            )

            st.subheader("Basic Series Circuit")

            st.write("""
            A series circuit has one continuous path for current.
            The components are connected along the same loop.
            """)

            st.code("""
                    Closed Switch
             + ----o-----o----[ Lamp ]----+
             |                           |
             |                           |
             +---------[ Battery ]-------+
            """, language="text")

            st.info("""
            In a single-loop circuit, opening the switch breaks the path.
            Current then becomes zero throughout the circuit.
            """)

            st.divider()

            # 6. INTERACTIVE LABORATORY
            st.header("6. Interactive Laboratory: Virtual Circuit Simulation")

            st.write("""
            Explore how voltage and resistance affect electric current.
            Change the values below and observe the calculated results.

            This is a simplified mathematical model of an ideal circuit.
            """)

            st.subheader("Adjust Your Circuit")

            col1, col2 = st.columns(2)

            with col1:
                circuit_voltage = st.slider(
                    "Battery Voltage (V)",
                    min_value=1,
                    max_value=24,
                    value=10,
                    step=1
                )

            with col2:
                circuit_resistance = st.slider(
                    "Circuit Resistance (Ω)",
                    min_value=1,
                    max_value=20,
                    value=5,
                    step=1
                )

            # Ohm's Law and electrical power calculations
            circuit_current = circuit_voltage / circuit_resistance
            circuit_power = circuit_voltage * circuit_current

            st.divider()

            st.subheader("Your Circuit Results")

            result1, result2, result3 = st.columns(3)

            with result1:
                st.metric(
                    "Voltage",
                    f"{circuit_voltage} V"
                )

            with result2:
                st.metric(
                    "Current",
                    f"{circuit_current:.2f} A"
                )

            with result3:
                st.metric(
                    "Resistance",
                    f"{circuit_resistance} Ω"
                )

            st.metric(
                "Electrical Power",
                f"{circuit_power:.2f} W"
            )

            st.latex(
                rf"I = \frac{{V}}{{R}} = "
                rf"\frac{{{circuit_voltage}}}{{{circuit_resistance}}} "
                rf"= {circuit_current:.2f}\ A"
            )

            st.latex(
                rf"P = V \cdot I = "
                rf"{circuit_voltage} \cdot {circuit_current:.2f} "
                rf"= {circuit_power:.2f}\ W"
            )

            st.subheader("What Happens When You Change the Values?")

            if circuit_current > 3:
                st.warning(
                    "The calculated current is relatively high for this "
                    "simulated circuit. Notice how increasing voltage or "
                    "decreasing resistance increases current."
                )
            elif circuit_current < 1:
                st.info(
                    "The calculated current is relatively low. "
                    "Higher resistance reduces the current when voltage "
                    "remains constant."
                )
            else:
                st.success(
                    "Your circuit is operating within the middle range "
                    "of this simulator's selected values."
                )

            st.markdown("**Experiment observations:**")

            st.write(
                f"- Voltage: {circuit_voltage} V"
            )
            st.write(
                f"- Resistance: {circuit_resistance} Ω"
            )
            st.write(
                f"- Resulting current: {circuit_current:.2f} A"
            )

            st.caption(
                "The simulator uses Ohm's Law. It does not represent "
                "the behavior or safety limits of a real electrical device."
            )

            st.divider()

            # 7. KNOWLEDGE CHECK
            st.header("7. Knowledge Check")

            st.write(
                "Test your understanding of electric charge, circuits, "
                "Ohm's Law, and electrical power."
            )

            score = 0

            st.subheader("Question 1: Conductors and Insulators")

            answer1 = st.radio(
                "Why are copper wires coated in plastic insulation?",
                [
                    "Plastic increases the electric current.",
                    "Copper conducts electricity, while plastic helps "
                    "prevent accidental contact and short circuits.",
                    "Plastic produces electrical energy."
                ],
                key="electricity_q1"
            )

            if answer1 == (
                "Copper conducts electricity, while plastic helps "
                "prevent accidental contact and short circuits."
            ):
                score += 1

            st.divider()

            st.subheader("Question 2: Electric Circuits")

            answer2 = st.radio(
                "What happens when a switch in a single-loop circuit is opened?",
                [
                    "Current increases.",
                    "Current remains unchanged.",
                    "Current becomes 0 A because the circuit is broken."
                ],
                key="electricity_q2"
            )

            if answer2 == (
                "Current becomes 0 A because the circuit is broken."
            ):
                score += 1

            st.divider()

            st.subheader("Question 3: Ohm's Law")

            st.write("""
            A 12 V battery is connected to a headlight with a resistance
            of 4 Ω. How much current flows through the headlight?
            """)

            answer3 = st.radio(
                "Select your answer:",
                ["2 A", "3 A", "4 A", "8 A"],
                key="electricity_q3"
            )

            if answer3 == "3 A":
                score += 1

            st.divider()

            st.subheader("Question 4: Electrical Power")

            st.write("""
            Using the current from Question 3, calculate the electrical
            power of the headlight.
            """)

            answer4 = st.radio(
                "Select your answer:",
                ["12 W", "24 W", "36 W", "48 W"],
                key="electricity_q4"
            )

            if answer4 == "36 W":
                score += 1

            st.divider()

            if st.button("Submit Knowledge Check", key="electricity_submit"):
                st.subheader("Your Results")

                st.metric(
                    "Final Score",
                    f"{score}/4"
                )

                if score == 4:
                    st.success(
                        "Excellent! You understand the basic principles "
                        "of electricity."
                    )
                elif score >= 2:
                    st.info(
                        "Good progress! Review the questions you missed "
                        "and try again."
                    )
                else:
                    st.warning(
                        "Keep studying! Review the theory and worked "
                        "examples before trying again."
                    )

            with st.expander("Click to Reveal Answers"):
                st.markdown("""
                **1. Why are copper wires coated in plastic?**

                Copper is a conductor that carries current efficiently.
                Plastic is an insulator that helps prevent accidental
                contact and short circuits.

                **2. What happens when a switch is opened?**

                Current becomes 0 A because the circuit is no longer
                a complete path.

                **3. How much current flows through the headlight?**

                Using Ohm's Law:

                I = V / R = 12 / 4 = **3 A**

                **4. How much electrical power does the headlight consume?**

                Using the electrical power formula:

                P = V × I = 12 × 3 = **36 W**
                """)
                
        else:
            st.info(
                "The educational content for this lesson is currently "
                "being developed."
            )


# ==========================================
# CHEMISTRY LAB
# ==========================================

elif st.session_state.page == "Chemistry Lab":

    chemistry_lessons = [
        "Atomic Structure",
        "Chemical Elements and the Periodic Table",
        "Molecules and Chemical Compounds",
        "Properties of Matter",
        "Introduction to Chemical Reactions"
    ]

    # SHOW CHEMISTRY LESSON CARDS
    if st.session_state.selected_lesson is None:

        st.title("Chemistry Lab")

        st.write(
            "Explore atoms, elements, molecules, "
            "matter, and chemical reactions."
        )

        st.divider()

        col1, col2 = st.columns(2)

        for index, lesson in enumerate(chemistry_lessons):

            current_col = col1 if index % 2 == 0 else col2

            with current_col:

                with st.container(border=True):

                    st.subheader(lesson)

                    st.write(
                        "Explore chemical concepts, theories, "
                        "examples, and interactive activities."
                    )

                    if st.button(
                        "Explore Lesson →",
                        key=f"chemistry_lesson_{index}",
                        use_container_width=True
                    ):

                        st.session_state.selected_lesson = lesson
                        st.rerun()


    # SHOW INDIVIDUAL CHEMISTRY LESSON PAGE
    else:

        lesson = st.session_state.selected_lesson

        if st.button("← Back to Chemistry Lab"):
            st.session_state.selected_lesson = None
            st.rerun()

        st.divider()

        st.title(lesson)


        if lesson == "Atomic Structure":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            An atom is the basic building block of matter and the smallest
            unit of an element that retains its chemical properties.

            Everything around us, including solids, liquids, and gases,
            is made of atoms. Plasma, another state of matter, consists
            mainly of charged particles such as ions and free electrons.

            An element is a pure substance made of only one type of atom.
            Examples include gold, oxygen, and carbon.

            Each element has a unique number of protons, which determines
            its identity.
            """)

            st.info(
                "Atoms are extremely small, but their structure determines "
                "the properties of all chemical elements."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.write("""
            An atom consists of two main regions: a central nucleus and
            an electron cloud surrounding it.
            """)

            with st.expander("The Atomic Nucleus"):
                st.write("""
                The nucleus is the tiny, dense center of an atom.

                It contains protons and neutrons and accounts for almost
                all the atom's mass.

                - Protons have a positive electrical charge.
                - Neutrons have no electrical charge.
                """)

            with st.expander("Electron Shells and the Electron Cloud"):
                st.write("""
                Electrons are negatively charged particles found in the
                electron cloud surrounding the nucleus.

                They occupy energy levels commonly represented as electron
                shells.

                The electrons in the outermost shell are called valence
                electrons. They play an important role in chemical bonding
                and reactions.
                """)

            with st.expander("The Three Subatomic Particles"):
                particle_data = {
                    "Particle": ["Proton", "Neutron", "Electron"],
                    "Symbol": ["p+", "n0", "e-"],
                    "Location": [
                        "Nucleus",
                        "Nucleus",
                        "Electron cloud"
                    ],
                    "Charge": ["+1", "0", "-1"],
                    "Approximate Mass": [
                        "1 amu",
                        "1 amu",
                        "1/1836 amu"
                    ]
                }

                st.table(particle_data)

                st.write("""
                Protons determine the identity of an element.
                Neutrons contribute to atomic mass and help stabilize
                the nucleus.
                Electrons are involved in chemical bonding and determine
                the charge of ions.
                """)

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS
            # ==========================================

            st.subheader("3. Key Formulas")

            st.markdown("**Atomic Number (Z)**")
            st.latex(r"Z = \text{Number of protons}")

            st.write(
                "The atomic number identifies an element because every "
                "element has a unique number of protons."
            )

            st.markdown("**Mass Number (A)**")
            st.latex(r"A = \text{Protons} + \text{Neutrons}")

            st.markdown("**Number of Neutrons**")
            st.latex(r"\text{Neutrons} = A - Z")

            st.markdown("**Neutral Atom**")
            st.latex(r"\text{Protons} = \text{Electrons}")

            st.markdown("**Net Electrical Charge**")
            st.latex(r"\text{Charge} = \text{Protons} - \text{Electrons}")

            st.caption(
                "Note: The mass number is the total number of protons "
                "and neutrons in an atom's nucleus."
            )

            st.divider()

            # ==========================================
            # 4. WORKED EXAMPLES
            # ==========================================

            st.subheader("4. Worked Examples")

            with st.expander("Example 1: Finding the number of neutrons"):
                st.write("""
                An atom has an atomic number of 11 and a mass number of 23.

                **Step 1:** Identify the values.

                - Atomic number (Z) = 11
                - Mass number (A) = 23

                **Step 2:** Apply the formula.

                Neutrons = A - Z

                Neutrons = 23 - 11

                **Answer: 12 neutrons.**
                """)

            with st.expander("Example 2: Identifying a neutral atom"):
                st.write("""
                An atom contains 6 protons and 6 electrons.

                Since the number of protons equals the number of electrons,
                the positive and negative charges balance each other.

                **Answer: The atom is electrically neutral.**
                """)

            with st.expander("Example 3: Finding an ion's charge"):
                st.write("""
                An atom contains 8 protons and 10 electrons.

                Charge = Protons - Electrons

                Charge = 8 - 10 = -2

                **Answer: The atom has a -2 charge.**
                """)

            st.divider()

            # ==========================================
            # 5. VISUAL LEARNING
            # ==========================================

            st.subheader("5. Visual Learning")

            st.write("""
            The following simplified diagram shows the main parts
            of an atom.
            """)

            st.code("""
                       e-                 e-
                  ( Electron Shell )

                         [ p+ n0 ]
                         [ n0 p+ ]
                           Nucleus

                  ( Electron Shell )
                       e-       e-
            """)

            st.caption(
                "Simplified illustration. Real atoms do not have electrons "
                "moving in fixed circular paths like planets."
            )

            st.markdown("**Understanding the diagram:**")

            st.markdown("""
            - **Nucleus:** Contains protons and neutrons.
            - **Protons:** Positively charged particles.
            - **Neutrons:** Particles with no electrical charge.
            - **Electrons:** Negatively charged particles surrounding "
            "the nucleus.
            """)

            st.divider()

            # ==========================================
            # 6. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("6. Interactive Laboratory: Atom Builder")

            st.write("""
            Explore how changing the number of protons, neutrons, and
            electrons affects an atom's identity, mass number, and charge.
            """)

            elements = {
                1: "Hydrogen",
                2: "Helium",
                3: "Lithium",
                4: "Beryllium",
                5: "Boron",
                6: "Carbon",
                7: "Nitrogen",
                8: "Oxygen",
                9: "Fluorine",
                10: "Neon",
                11: "Sodium",
                12: "Magnesium",
                13: "Aluminum",
                14: "Silicon",
                15: "Phosphorus",
                16: "Sulfur",
                17: "Chlorine",
                18: "Argon",
                19: "Potassium",
                20: "Calcium"
            }

            st.markdown("**Adjust the subatomic particles:**")

            protons = st.slider(
                "Number of protons",
                min_value=1,
                max_value=20,
                value=6,
                key="atom_builder_protons"
            )

            neutrons = st.slider(
                "Number of neutrons",
                min_value=0,
                max_value=30,
                value=6,
                key="atom_builder_neutrons"
            )

            electrons = st.slider(
                "Number of electrons",
                min_value=0,
                max_value=20,
                value=6,
                key="atom_builder_electrons"
            )

            mass_number = protons + neutrons
            net_charge = protons - electrons
            element_name = elements[protons]

            st.markdown("**Your atom's results:**")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Atomic Number", protons)

            with col2:
                st.metric("Mass Number", mass_number)

            with col3:
                st.metric("Net Charge", net_charge)

            st.success(f"Element identified: {element_name}")

            if net_charge == 0:
                st.info("This is a neutral atom.")
            elif net_charge > 0:
                st.warning(
                    f"This is a positive ion with a +{net_charge} charge."
                )
            else:
                st.warning(
                    f"This is a negative ion with a {net_charge} charge."
                )

            st.markdown("**Simplified electron shell distribution:**")

            remaining_electrons = electrons
            shell_capacities = [2, 8, 8, 2]
            shell_results = []

            for index, capacity in enumerate(shell_capacities):
                in_shell = min(remaining_electrons, capacity)
                shell_results.append(in_shell)
                remaining_electrons -= in_shell

            for index, count in enumerate(shell_results):
                st.write(f"Shell {index + 1}: {count} electron(s)")

            if remaining_electrons > 0:
                st.caption(
                    f"{remaining_electrons} additional electron(s) "
                    "are not represented in this simplified model."
                )

            st.caption(
                "This simplified model covers basic electron distribution "
                "for the first 20 elements. It does not determine isotope "
                "stability or predict radioactive decay."
            )

            st.divider()

            # ==========================================
            # 7. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("7. Knowledge Check")

            st.write(
                "Test your understanding of atomic structure."
            )

            q1 = st.radio(
                "1. Which subatomic particle determines the identity "
                "of an element?",
                [
                    "Electron",
                    "Neutron",
                    "Proton",
                    "Nucleus"
                ],
                key="atomic_q1"
            )

            q2 = st.radio(
                "2. An aluminum atom has an atomic number of 13 and "
                "a mass number of 27. How many neutrons does it have?",
                [
                    "13",
                    "14",
                    "27",
                    "40"
                ],
                key="atomic_q2"
            )

            q3 = st.radio(
                "3. An atom has 8 protons and 10 electrons. "
                "What is its electrical charge?",
                [
                    "+2",
                    "-2",
                    "0",
                    "+8"
                ],
                key="atomic_q3"
            )

            if st.button(
                "Submit Answers",
                key="atomic_submit"
            ):

                score = 0

                if q1 == "Proton":
                    score += 1

                if q2 == "14":
                    score += 1

                if q3 == "-2":
                    score += 1

                st.session_state.atomic_score = score

            if "atomic_score" in st.session_state:

                score = st.session_state.atomic_score

                st.metric("Your Score", f"{score}/3")

                if score == 3:
                    st.success(
                        "Excellent! You answered all questions correctly."
                    )
                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )
                else:
                    st.warning(
                        "Keep studying. Review the lesson and try again."
                    )

                with st.expander("View Correct Answers"):

                    st.write("""
                    1. Proton: The number of protons determines the
                       element's identity.

                    2. 14 neutrons: 27 - 13 = 14.

                    3. -2 charge: 8 protons - 10 electrons = -2.
                    """)

        elif lesson == "Chemical Elements and the Periodic Table":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            Chemical elements are pure substances made of only one type
            of atom. They cannot be broken down into simpler substances
            by ordinary chemical means.

            There are 118 officially recognized chemical elements,
            ranging from Hydrogen (atomic number 1) to Oganesson
            (atomic number 118).

            The periodic table organizes these elements according to
            increasing atomic number and repeating chemical and
            physical properties.
            """)

            st.info(
                "The atomic number determines an element's identity "
                "and its position in the periodic table."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.markdown("**Chemical Symbols**")

            st.write("""
            Every element has a chemical symbol consisting of one or
            two letters. The first letter is always capitalized, and
            the second letter, if present, is lowercase.

            Examples:
            - H = Hydrogen
            - Na = Sodium
            - Fe = Iron
            - Cl = Chlorine
            """)

            st.markdown("**Atomic Number (Z)**")

            st.write("""
            The atomic number represents the number of protons in an
            atom's nucleus. It uniquely identifies each element.
            """)

            st.markdown("**Atomic Mass**")

            st.write("""
            The average atomic mass is the weighted average of the
            masses of an element's naturally occurring isotopes.
            It is measured in atomic mass units (u or amu).
            """)

            st.markdown("**Groups and Periods**")

            st.write("""
            The periodic table is organized into:

            - **18 groups:** Vertical columns. Elements in the same
              group generally have similar chemical properties.
            - **7 periods:** Horizontal rows. Elements in the same
              period have the same number of occupied electron shells.
            """)

            st.markdown("**Main Element Categories**")

            category_data = {
                "Category": [
                    "Metals",
                    "Nonmetals",
                    "Metalloids"
                ],
                "Location": [
                    "Left and center of the table",
                    "Upper right, plus Hydrogen",
                    "Along the zig-zag staircase"
                ],
                "Properties": [
                    "Usually shiny, malleable, ductile, "
                    "and good conductors",
                    "Often poor conductors; many are gases",
                    "Intermediate properties; often "
                    "semiconductors"
                ],
                "Examples": [
                    "Iron, Copper, Sodium",
                    "Oxygen, Carbon, Chlorine",
                    "Boron, Silicon, Germanium"
                ]
            }

            st.table(category_data)

            st.caption(
                "Mercury is an exception among metals because it is "
                "liquid at room temperature."
            )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.markdown("**Atomic Number**")

            st.latex(
                r"Z = \text{Number of Protons}"
            )

            st.markdown("**Neutral Atom**")

            st.latex(
                r"Z = \text{Protons} = \text{Electrons}"
            )

            st.markdown("**Average Atomic Mass**")

            st.latex(
                r"\text{Average Mass} = "
                r"\sum(\text{Isotope Mass} \times "
                r"\text{Fractional Abundance})"
            )

            st.write("""
            To calculate average atomic mass:

            1. Convert each isotope's percentage abundance into a decimal.
            2. Multiply each isotope's mass by its fractional abundance.
            3. Add the results together.
            """)

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            The periodic table contains several important families.
            Elements in these groups share characteristic properties.
            """)

            family_data = {
                "Family": [
                    "Alkali Metals",
                    "Alkaline Earth Metals",
                    "Transition Metals",
                    "Metalloid Staircase",
                    "Halogens",
                    "Noble Gases"
                ],
                "Group": [
                    "1 (excluding Hydrogen)",
                    "2",
                    "3–12",
                    "Along the staircase",
                    "17",
                    "18"
                ],
                "Valence Electrons / Characteristics": [
                    "1; highly reactive metals",
                    "2; reactive metals",
                    "Metallic properties",
                    "Intermediate properties",
                    "7; highly reactive nonmetals",
                    "Full outer electron shells"
                ]
            }

            st.table(family_data)

            st.markdown("**How the Periodic Table Changes Across a Period**")

            st.write("""
            Elements generally transition from metallic to nonmetallic
            properties as you move from left to right across a period.
            """)

            st.code("""
            PERIOD 3

            Na  ->  Mg  ->  Al  ->  Si  ->  P  ->  S  ->  Cl  ->  Ar

            Metal                 Metalloid       Nonmetals
            """)

            st.caption(
                "Simplified classification of Period 3. "
                "Silicon is a metalloid."
            )

            st.markdown(
                "[Explore the Royal Society of Chemistry's "
                "Visual Periodic Table](https://www.google.com/goto?url=CAESVwHEIkXX1U5dCMSyUicerDIRvoYJEScMcH65qJkV7TEtDi-zUk9_TpyvtVboLyozes2xCtnG330yQfjQHLvyX7y55RBfTX36mayw9_Dorht-UpnNBi72JA)"
            )

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("5. Interactive Laboratory: Element Explorer")

            st.write("""
            Explore selected elements and investigate their atomic
            information, position, and classification.
            """)

            element_data = {
                "Hydrogen": {
                    "symbol": "H",
                    "number": 1,
                    "mass": 1.008,
                    "group": 1,
                    "period": 1,
                    "category": "Nonmetal"
                },
                "Lithium": {
                    "symbol": "Li",
                    "number": 3,
                    "mass": 6.94,
                    "group": 1,
                    "period": 2,
                    "category": "Metal"
                },
                "Boron": {
                    "symbol": "B",
                    "number": 5,
                    "mass": 10.81,
                    "group": 13,
                    "period": 2,
                    "category": "Metalloid"
                },
                "Carbon": {
                    "symbol": "C",
                    "number": 6,
                    "mass": 12.011,
                    "group": 14,
                    "period": 2,
                    "category": "Nonmetal"
                },
                "Nitrogen": {
                    "symbol": "N",
                    "number": 7,
                    "mass": 14.007,
                    "group": 15,
                    "period": 2,
                    "category": "Nonmetal"
                },
                "Oxygen": {
                    "symbol": "O",
                    "number": 8,
                    "mass": 15.999,
                    "group": 16,
                    "period": 2,
                    "category": "Nonmetal"
                },
                "Neon": {
                    "symbol": "Ne",
                    "number": 10,
                    "mass": 20.180,
                    "group": 18,
                    "period": 2,
                    "category": "Nonmetal"
                },
                "Sodium": {
                    "symbol": "Na",
                    "number": 11,
                    "mass": 22.990,
                    "group": 1,
                    "period": 3,
                    "category": "Metal"
                },
                "Magnesium": {
                    "symbol": "Mg",
                    "number": 12,
                    "mass": 24.305,
                    "group": 2,
                    "period": 3,
                    "category": "Metal"
                },
                "Aluminum": {
                    "symbol": "Al",
                    "number": 13,
                    "mass": 26.982,
                    "group": 13,
                    "period": 3,
                    "category": "Metal"
                },
                "Silicon": {
                    "symbol": "Si",
                    "number": 14,
                    "mass": 28.085,
                    "group": 14,
                    "period": 3,
                    "category": "Metalloid"
                },
                "Phosphorus": {
                    "symbol": "P",
                    "number": 15,
                    "mass": 30.974,
                    "group": 15,
                    "period": 3,
                    "category": "Nonmetal"
                },
                "Sulfur": {
                    "symbol": "S",
                    "number": 16,
                    "mass": 32.06,
                    "group": 16,
                    "period": 3,
                    "category": "Nonmetal"
                },
                "Chlorine": {
                    "symbol": "Cl",
                    "number": 17,
                    "mass": 35.45,
                    "group": 17,
                    "period": 3,
                    "category": "Nonmetal"
                },
                "Argon": {
                    "symbol": "Ar",
                    "number": 18,
                    "mass": 39.948,
                    "group": 18,
                    "period": 3,
                    "category": "Nonmetal"
                },
                "Potassium": {
                    "symbol": "K",
                    "number": 19,
                    "mass": 39.098,
                    "group": 1,
                    "period": 4,
                    "category": "Metal"
                },
                "Iron": {
                    "symbol": "Fe",
                    "number": 26,
                    "mass": 55.845,
                    "group": 8,
                    "period": 4,
                    "category": "Metal"
                }
            }

            selected_element = st.selectbox(
                "Select a chemical element:",
                list(element_data.keys()),
                index=list(element_data.keys()).index("Silicon"),
                key="periodic_table_element"
            )

            selected_data = element_data[selected_element]

            st.markdown(
                f"### {selected_data['symbol']} - {selected_element}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Atomic Number",
                    selected_data["number"]
                )

            with col2:
                st.metric(
                    "Atomic Mass",
                    f"{selected_data['mass']} u"
                )

            with col3:
                st.metric(
                    "Group",
                    selected_data["group"]
                )

            st.write(
                f"**Period:** {selected_data['period']}"
            )

            st.write(
                f"**Classification:** {selected_data['category']}"
            )

            st.divider()

            st.markdown("**Experiment 1: Compare Period 3**")

            period_three = [
                "Sodium",
                "Magnesium",
                "Aluminum",
                "Silicon",
                "Phosphorus",
                "Sulfur",
                "Chlorine",
                "Argon"
            ]

            period_choice = st.selectbox(
                "Choose an element from Period 3:",
                period_three,
                key="period_three_element"
            )

            period_info = element_data[period_choice]

            st.success(
                f"{period_choice} ({period_info['symbol']}) is a "
                f"{period_info['category']} in Group "
                f"{period_info['group']}."
            )

            st.write(
                "Observe how the classification changes as you move "
                "across the period."
            )

            st.divider()

            st.markdown("**Experiment 2: Boron Isotope Calculator**")

            st.write("""
            Boron has two naturally occurring isotopes:

            - Boron-10: 10.013 amu, with 19.9% abundance.
            - Boron-11: 11.009 amu, with 80.1% abundance.
            """)

            boron_10_mass = 10.013
            boron_10_abundance = 0.199

            boron_11_mass = 11.009
            boron_11_abundance = 0.801

            boron_average = (
                boron_10_mass * boron_10_abundance
                + boron_11_mass * boron_11_abundance
            )

            st.latex(
                r"(10.013 \times 0.199) + "
                r"(11.009 \times 0.801)"
            )

            st.metric(
                "Calculated Average Atomic Mass",
                f"{boron_average:.4f} amu"
            )

            st.caption(
                "The result is approximately 10.81 amu."
            )

            st.markdown(
                "[Explore the Ptable Element Explorer]"
                "(https://www.google.com/goto?url=CAESSwHEIkXXapLGHpNj8lcHG82KpRGv_wiW8NGCRiCsl3zx12hD0MAFYobN-Pmd75ruigsdIPwRTW1DsMmZgk8mu6u9pee_0VYNAfQycA)"
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write(
                "Answer the following questions to test your "
                "understanding of chemical elements and the periodic table."
            )

            q1 = st.radio(
                "1. Which pair of elements has the most similar "
                "chemical reactivity?",
                [
                    "A) Carbon and Nitrogen",
                    "B) Lithium and Potassium",
                    "C) Sodium and Chlorine",
                    "D) Iron and Neon"
                ],
                key="periodic_q1"
            )

            st.markdown("**2. Identify the element with atomic number 15.**")

            q2_element = st.selectbox(
                "Element name:",
                [
                    "Select an answer",
                    "Phosphorus",
                    "Silicon",
                    "Sulfur",
                    "Chlorine"
                ],
                key="periodic_q2_element"
            )

            q2_group = st.selectbox(
                "Group number:",
                [
                    "Select an answer",
                    "13",
                    "14",
                    "15",
                    "16",
                    "17"
                ],
                key="periodic_q2_group"
            )

            q2_period = st.selectbox(
                "Period number:",
                [
                    "Select an answer",
                    "2",
                    "3",
                    "4"
                ],
                key="periodic_q2_period"
            )

            q2_category = st.selectbox(
                "Classification:",
                [
                    "Select an answer",
                    "Metal",
                    "Nonmetal",
                    "Metalloid"
                ],
                key="periodic_q2_category"
            )

            q3 = st.number_input(
                "3. Calculate Boron's average atomic mass "
                "using its two isotopes. Enter your answer in amu:",
                min_value=0.0,
                max_value=20.0,
                value=0.0,
                step=0.01,
                format="%.4f",
                key="periodic_q3"
            )

            if st.button(
                "Submit Answers",
                key="periodic_submit"
            ):

                score = 0

                if q1 == "B) Lithium and Potassium":
                    score += 1

                if (
                    q2_element == "Phosphorus"
                    and q2_group == "15"
                    and q2_period == "3"
                    and q2_category == "Nonmetal"
                ):
                    score += 1

                if abs(q3 - 10.8108) <= 0.02:
                    score += 1

                st.session_state.periodic_score = score

            if "periodic_score" in st.session_state:

                score = st.session_state.periodic_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You answered all three questions correctly."
                    )
                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )
                else:
                    st.warning(
                        "Keep studying the periodic table and try again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1:** B) Lithium and Potassium.
                    Both belong to Group 1, the alkali metals.

                    **Question 2:** Phosphorus (P).
                    - Atomic number: 15
                    - Group: 15
                    - Period: 3
                    - Classification: Nonmetal

                    **Question 3:** Approximately 10.81 amu.

                    Calculation:

                    - 10.013 × 0.199 = 1.992587
                    - 11.009 × 0.801 = 8.818209
                    - Total = 10.810796 amu
                    """)

        elif lesson == "Molecules and Chemical Compounds":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            Molecules are groups of two or more atoms chemically bonded
            together that act as a single unit.

            Molecules can contain atoms of the same element, such as
            oxygen gas (O2), or atoms of different elements, such as
            water (H2O).

            Chemical compounds are pure substances formed when atoms
            of two or more different elements chemically combine in
            a fixed ratio.

            Examples include:
            - Water (H2O)
            - Carbon dioxide (CO2)
            - Sodium chloride (NaCl)

            Atoms form chemical bonds through interactions involving
            their outermost electrons, called valence electrons.
            They can share or transfer electrons to achieve more
            stable arrangements.
            """)

            st.info(
                "A molecule can contain the same element or different "
                "elements. A chemical compound must contain at least "
                "two different elements."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.markdown("**Chemical Bonds**")

            st.write("""
            Chemical bonds are attractive forces that hold atoms
            together in molecules and compounds.

            Two important types of chemical bonds are covalent
            and ionic bonds.
            """)

            bond_data = {
                "Bond / Structure": [
                    "Covalent Bond",
                    "Ionic Bond",
                    "Elemental Molecule",
                    "Molecular Compound"
                ],
                "How It Forms": [
                    "Atoms share pairs of valence electrons",
                    "Electrons are transferred, creating oppositely "
                    "charged ions",
                    "Atoms of the same element bond together",
                    "Atoms of different elements bond covalently"
                ],
                "Elements Involved": [
                    "Nonmetal + Nonmetal",
                    "Usually Metal + Nonmetal",
                    "One element",
                    "Two or more nonmetals"
                ],
                "Example": [
                    "Water (H2O), Carbon Dioxide (CO2)",
                    "Sodium Chloride (NaCl)",
                    "Oxygen (O2), Ozone (O3)",
                    "Methane (CH4)"
                ]
            }

            st.table(bond_data)

            st.markdown("**Understanding Molecular Structures**")

            st.write("""
            Molecular structure describes the three-dimensional
            arrangement of atoms within a molecule.

            The arrangement of atoms affects properties such as:
            - Molecular shape
            - Polarity
            - Boiling point
            - Chemical behavior

            Different molecules can have different shapes even when
            they contain similar types of atoms.
            """)

            with st.expander("Covalent Bonds"):
                st.write("""
                Covalent bonds form when atoms share pairs of electrons.

                Examples:
                - H2O: Water
                - CO2: Carbon dioxide
                - O2: Oxygen gas

                Covalent bonds can be single, double, or triple bonds,
                depending on the number of shared electron pairs.
                """)

            with st.expander("Ionic Bonds"):
                st.write("""
                Ionic bonds form through the attraction between
                positively and negatively charged ions.

                For example, sodium chloride (NaCl) forms when sodium
                transfers an electron to chlorine.

                Ionic substances generally form repeating crystal
                lattices rather than separate molecules.
                """)

            with st.expander("Molecules and Compounds"):
                st.write("""
                An elemental molecule contains atoms of only one
                element. Oxygen gas (O2) is an example.

                A molecular compound contains atoms of different
                elements joined by covalent bonds. Water (H2O) is
                an example.

                Therefore, every molecular compound is a molecule,
                but not every molecule is a compound.
                """)

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.markdown("**Chemical Formulas**")

            st.write("""
            A chemical formula uses element symbols and numerical
            subscripts to show which elements are present and how
            many atoms of each element are included.
            """)

            st.markdown("**Subscripts**")

            st.write("""
            A subscript is a small number written to the lower right
            of an element symbol. It indicates how many atoms of
            that element are present.

            If there is no subscript, the number of atoms is 1.
            """)

            st.latex(
                r"\mathrm{H_2O} = 2\ H + 1\ O"
            )

            st.write(
                "One water molecule contains 2 hydrogen atoms and "
                "1 oxygen atom, for 3 atoms in total."
            )

            st.markdown("**Coefficients**")

            st.write("""
            A coefficient is a number placed before a chemical formula.
            It multiplies every atom in the formula.
            """)

            st.latex(
                r"3\mathrm{CO_2} = 3\ C + 6\ O"
            )

            st.markdown("**Parentheses in Chemical Formulas**")

            st.write("""
            A subscript outside parentheses multiplies every atom
            inside those parentheses.
            """)

            st.latex(
                r"\mathrm{Ca(OH)_2} = 1\ Ca + 2\ O + 2\ H"
            )

            st.info(
                "Remember: Subscripts describe the composition of one "
                "formula unit or molecule. Coefficients describe how "
                "many formula units or molecules are present."
            )

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Chemists use molecular models to represent how atoms
            are connected and arranged in three dimensions.
            """)

            with st.expander("Ball-and-Stick Models"):
                st.write("""
                Ball-and-stick models represent atoms as balls and
                chemical bonds as connecting sticks.

                They help visualize:
                - Which atoms are bonded.
                - The number of bonds.
                - The angles between bonds.
                - The overall molecular shape.
                """)

            with st.expander("Space-Filling Models"):
                st.write("""
                Space-filling models represent atoms using connected
                spheres that show their relative sizes and the
                space occupied by a molecule.

                They help visualize the overall shape and volume
                of a molecule.
                """)

            st.markdown("**Common Molecular Structures**")

            st.markdown("**1. Oxygen Gas (O2)**")

            st.code("""
            O = O
            """)

            st.write("""
            - Two oxygen atoms.
            - One double covalent bond.
            - Linear structure.
            - Molecule, but not a compound.
            """)

            st.markdown("**2. Water (H2O)**")

            st.code("""
                O
               / \\
              H   H
            """)

            st.write("""
            - Two hydrogen atoms and one oxygen atom.
            - Two single covalent bonds.
            - Bent molecular shape.
            - Bond angle of approximately 104.5 degrees.
            """)

            st.markdown("**3. Carbon Dioxide (CO2)**")

            st.code("""
            O = C = O
            """)

            st.write("""
            - One carbon atom and two oxygen atoms.
            - Two double covalent bonds.
            - Linear molecular shape.
            - Bond angle of 180 degrees.
            """)

            st.caption(
                "These are simplified diagrams, not accurate "
                "three-dimensional molecular models."
            )

            st.markdown(
                "[Explore interactive molecular models with MolView]"
                "(https://www.google.com/goto?url=CAESTAHEIkXX6lwO9xC5FpVptAP6fD4aLO_2LQIYILfKHosGNYD2ZFPN0wjTNIi8rbR2MNTH25J6AgI-ZmIOpsOERciFwEgyJAJCh65d6XQ)"
            )

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("5. Interactive Laboratory: Molecular Formula Explorer")

            st.write("""
            Explore chemical formulas and discover how many atoms
            of each element are present.

            Select a formula to inspect its composition.
            """)

            formula_data = {
                "Water (H2O)": {
                    "formula": "H2O",
                    "atoms": {
                        "Hydrogen (H)": 2,
                        "Oxygen (O)": 1
                    },
                    "molecules": 1
                },
                "Oxygen Gas (O2)": {
                    "formula": "O2",
                    "atoms": {
                        "Oxygen (O)": 2
                    },
                    "molecules": 1
                },
                "Carbon Dioxide (CO2)": {
                    "formula": "CO2",
                    "atoms": {
                        "Carbon (C)": 1,
                        "Oxygen (O)": 2
                    },
                    "molecules": 1
                },
                "Three Carbon Dioxide Molecules (3CO2)": {
                    "formula": "3CO2",
                    "atoms": {
                        "Carbon (C)": 3,
                        "Oxygen (O)": 6
                    },
                    "molecules": 3
                },
                "Calcium Hydroxide (Ca(OH)2)": {
                    "formula": "Ca(OH)2",
                    "atoms": {
                        "Calcium (Ca)": 1,
                        "Oxygen (O)": 2,
                        "Hydrogen (H)": 2
                    },
                    "molecules": 1
                },
                "Magnesium Nitrate (Mg(NO3)2)": {
                    "formula": "Mg(NO3)2",
                    "atoms": {
                        "Magnesium (Mg)": 1,
                        "Nitrogen (N)": 2,
                        "Oxygen (O)": 6
                    },
                    "molecules": 1
                },
                "Two Water Molecules (2H2O)": {
                    "formula": "2H2O",
                    "atoms": {
                        "Hydrogen (H)": 4,
                        "Oxygen (O)": 2
                    },
                    "molecules": 2
                },
                "Hydrogen Peroxide (H2O2)": {
                    "formula": "H2O2",
                    "atoms": {
                        "Hydrogen (H)": 2,
                        "Oxygen (O)": 2
                    },
                    "molecules": 1
                }
            }

            selected_formula = st.selectbox(
                "Choose a chemical formula:",
                list(formula_data.keys()),
                key="molecule_formula_choice"
            )

            selected_formula_data = formula_data[selected_formula]

            st.markdown(
                f"### Formula: {selected_formula_data['formula']}"
            )

            st.markdown("**Atom composition:**")

            total_atoms = 0

            for element, count in selected_formula_data["atoms"].items():
                st.write(f"- {element}: **{count} atom(s)**")
                total_atoms += count

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Atoms", total_atoms)

            with col2:
                st.metric(
                    "Number of Molecules / Units",
                    selected_formula_data["molecules"]
                )

            st.success(
                "Formula analysis complete. Examine how coefficients, "
                "subscripts, and parentheses affect atom counts."
            )

            st.divider()

            st.markdown("**Experiment: Compare 2H2O and H2O2**")

            st.write("""
            These formulas contain the same total number of hydrogen
            and oxygen atoms, but they represent different substances.
            """)

            comparison_data = {
                "Formula": ["2H2O", "H2O2"],
                "Substance": [
                    "Water",
                    "Hydrogen Peroxide"
                ],
                "Molecules": [2, 1],
                "Hydrogen Atoms": [4, 2],
                "Oxygen Atoms": [2, 2],
                "Total Atoms": [6, 4]
            }

            st.table(comparison_data)

            st.caption(
                "The number of molecules and the way atoms are bonded "
                "make these formulas different substances."
            )

            st.markdown(
                "[Explore the PhET Build a Molecule Simulator]"
                "(https://www.google.com/goto?url=CAEScQHEIkXXUQcolXswyBe0TspqtvGjvFU9vMB19WdkvfBYqbFTSR2KfGOu868wRkcoNgscUyKMzxqlrQ2_wjqVJIawWIrPmsQObJ-lWIJ4EemIEJiI9dJAf_eaWfO9FyAliPHLgC6BU7Pbi0Yc-U4xCGkp)"
            )

            st.caption(
                "The built-in Formula Explorer works inside ScienceLab. "
                "The external simulator is an additional learning resource."
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write(
                "Test your understanding of molecules, compounds, "
                "chemical bonds, and chemical formulas."
            )

            q1 = st.radio(
                "1. Which substance is a molecule but NOT a "
                "chemical compound?",
                [
                    "A) Water (H2O)",
                    "B) Nitrogen gas (N2)",
                    "C) Carbon monoxide (CO)",
                    "D) Sodium chloride (NaCl)"
                ],
                key="molecules_q1"
            )

            st.markdown(
                "**2. How many atoms of each element are present "
                "in one formula unit of Magnesium Nitrate, Mg(NO3)2?**"
            )

            q2_magnesium = st.selectbox(
                "Magnesium (Mg) atoms:",
                ["Select an answer", "1", "2", "3"],
                key="molecules_q2_mg"
            )

            q2_nitrogen = st.selectbox(
                "Nitrogen (N) atoms:",
                ["Select an answer", "1", "2", "3", "6"],
                key="molecules_q2_n"
            )

            q2_oxygen = st.selectbox(
                "Oxygen (O) atoms:",
                ["Select an answer", "2", "3", "6", "9"],
                key="molecules_q2_o"
            )

            q3 = st.radio(
                "3. What is the difference between 2H2O and H2O2?",
                [
                    "A) They represent exactly the same substance.",
                    "B) 2H2O represents two water molecules, "
                    "while H2O2 represents one hydrogen peroxide molecule.",
                    "C) 2H2O is one molecule, while H2O2 is two molecules.",
                    "D) H2O2 contains no hydrogen atoms."
                ],
                key="molecules_q3"
            )

            if st.button(
                "Submit Answers",
                key="molecules_submit"
            ):

                score = 0

                if q1 == "B) Nitrogen gas (N2)":
                    score += 1

                if (
                    q2_magnesium == "1"
                    and q2_nitrogen == "2"
                    and q2_oxygen == "6"
                ):
                    score += 1

                if q3.startswith(
                    "B) 2H2O represents two water molecules"
                ):
                    score += 1

                st.session_state.molecules_score = score

            if "molecules_score" in st.session_state:

                score = st.session_state.molecules_score

                st.metric("Your Score", f"{score}/3")

                if score == 3:
                    st.success(
                        "Excellent! You answered all three questions correctly."
                    )
                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )
                else:
                    st.warning(
                        "Keep studying and review the lesson before trying again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: B) Nitrogen gas (N2).**

                    It is a molecule made of two atoms of the same
                    element, so it is not a chemical compound.

                    **Question 2: Magnesium Nitrate (Mg(NO3)2).**

                    - Magnesium: 1 atom
                    - Nitrogen: 2 atoms
                    - Oxygen: 6 atoms
                    - Total: 9 atoms

                    **Question 3:**

                    - 2H2O represents two separate water molecules.
                      Together they contain 4 hydrogen atoms and
                      2 oxygen atoms.
                    - H2O2 represents one hydrogen peroxide molecule.
                      It contains 2 hydrogen atoms and 2 oxygen atoms.
                    """)

        elif lesson == "Properties of Matter":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            Matter is anything that has mass and takes up space
            (volume). Rocks, water, air, and living organisms
            are all examples of matter.

            Properties of matter are characteristics that help
            us describe, compare, and identify substances.

            These properties are divided into two main categories:

            - Physical properties: Characteristics that can be
              observed or measured without changing a substance's
              chemical identity.
            - Chemical properties: Characteristics that describe
              how a substance reacts to form new substances.
            """)

            st.info(
                "Mass and volume describe matter, while physical "
                "and chemical properties help us identify and "
                "understand different substances."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.markdown("**Mass (m)**")

            st.write("""
            Mass is the amount of matter in an object.

            It is commonly measured in:
            - Grams (g)
            - Kilograms (kg)

            Mass remains constant regardless of an object's location.
            """)

            st.markdown("**Volume (V)**")

            st.write("""
            Volume is the amount of three-dimensional space
            an object occupies.

            Common units include:
            - Milliliters (mL)
            - Liters (L)
            - Cubic centimeters (cm3)

            One milliliter is equal to one cubic centimeter.
            """)

            st.latex(
                r"1\ \mathrm{mL} = 1\ \mathrm{cm^3}"
            )

            st.markdown("**Density (D)**")

            st.write("""
            Density is the ratio of an object's mass to its volume.

            It describes how much matter is contained within
            a certain amount of space.

            Density is an intensive property, meaning it does
            not depend on the amount of substance present.
            """)

            st.markdown("**Physical Properties**")

            st.write("""
            Physical properties can be observed or measured
            without forming a new substance.

            Examples:
            - Color
            - Melting point
            - Boiling point
            - Density
            - Electrical conductivity
            - Solubility
            """)

            st.markdown("**Chemical Properties**")

            st.write("""
            Chemical properties describe a substance's ability
            to undergo chemical reactions and form new substances.

            Examples:
            - Flammability
            - Reactivity with acids
            - Oxidation
            - Rusting of iron
            """)

            st.markdown("**States of Matter**")

            state_data = {
                "State": [
                    "Solid",
                    "Liquid",
                    "Gas"
                ],
                "Shape": [
                    "Definite",
                    "Takes container's shape",
                    "Fills container"
                ],
                "Volume": [
                    "Definite",
                    "Definite",
                    "Indefinite"
                ],
                "Particle Arrangement": [
                    "Tightly packed and orderly",
                    "Close together, randomly arranged",
                    "Far apart"
                ],
                "Particle Motion": [
                    "Vibrate in place",
                    "Slide past each other",
                    "Move rapidly in all directions"
                ]
            }

            st.table(state_data)

            st.markdown("**Changes of State (Phase Changes)**")

            phase_data = {
                "Phase Change": [
                    "Melting",
                    "Freezing",
                    "Vaporization",
                    "Condensation",
                    "Sublimation",
                    "Deposition"
                ],
                "Transformation": [
                    "Solid to Liquid",
                    "Liquid to Solid",
                    "Liquid to Gas",
                    "Gas to Liquid",
                    "Solid to Gas",
                    "Gas to Solid"
                ],
                "Energy Transfer": [
                    "Absorbs heat",
                    "Releases heat",
                    "Absorbs heat",
                    "Releases heat",
                    "Absorbs heat",
                    "Releases heat"
                ]
            }

            st.table(phase_data)

            st.write("""
            Phase changes occur when matter absorbs or releases
            thermal energy. These are physical changes because
            the chemical identity of the substance remains the same.
            """)

            with st.expander("Why does matter change state?"):
                st.write("""
                Heating generally increases the average kinetic
                energy of particles, making them move more rapidly.

                Cooling removes thermal energy, reducing particle
                motion.

                The balance between particle motion and attractive
                forces helps determine whether a substance is
                solid, liquid, or gas.
                """)

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.markdown("**Density**")

            st.latex(
                r"D = \frac{m}{V}"
            )

            st.write(
                "Density equals mass divided by volume."
            )

            st.markdown("**Mass**")

            st.latex(
                r"m = D \times V"
            )

            st.write(
                "Mass equals density multiplied by volume."
            )

            st.markdown("**Volume**")

            st.latex(
                r"V = \frac{m}{D}"
            )

            st.write(
                "Volume equals mass divided by density."
            )

            st.markdown("**Water Displacement Method**")

            st.latex(
                r"V_{\text{object}} = V_{\text{final}} "
                r"- V_{\text{initial}}"
            )

            st.write("""
            This method measures the volume of an irregular object
            by observing how much the water level increases when
            the object is submerged.
            """)

            st.info("""
            **Density of water:** Approximately 1.0 g/mL.

            - An object with a density below 1.0 g/mL generally floats.
            - An object with a density above 1.0 g/mL generally sinks.

            This comparison assumes the object is placed in water
            under ordinary conditions and does not dissolve or react.
            """)

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Particle diagrams help explain how the arrangement
            and movement of particles differ between states of matter.
            """)

            st.markdown("**Solid**")

            st.code("""
            +-------------------+
            |                   |
            |   o o o o         |
            |   o o o o         |
            |   o o o o         |
            |                   |
            +-------------------+
            """)

            st.write("""
            Particles are tightly packed in an orderly arrangement.
            They vibrate around fixed positions.
            """)

            st.markdown("**Liquid**")

            st.code("""
            +-------------------+
            |                   |
            |                   |
            |    o  oo          |
            |   oo o o          |
            |   o oo o          |
            +-------------------+
            """)

            st.write("""
            Particles remain close together but are arranged
            randomly. They can move and slide past one another.
            """)

            st.markdown("**Gas**")

            st.code("""
            +-------------------+
            |  o --->           |
            |          o        |
            |     ^             |
            |  o       o --->   |
            |        v          |
            +-------------------+
            """)

            st.write("""
            Particles are far apart and move rapidly in random
            directions. Gases expand to fill their containers.
            """)

            st.caption(
                "These diagrams are simplified particle models. "
                "They are not drawn to scale."
            )

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("5. Interactive Laboratory: Matter Explorer")

            st.markdown("**Experiment 1: Density Calculator**")

            st.write("""
            Enter the mass and volume of a sample to calculate
            its density and predict whether it will float or sink
            in water.
            """)

            sample_mass = st.number_input(
                "Sample mass (g)",
                min_value=0.1,
                max_value=10000.0,
                value=54.0,
                step=1.0,
                key="matter_sample_mass"
            )

            sample_volume = st.number_input(
                "Sample volume (mL)",
                min_value=0.1,
                max_value=10000.0,
                value=20.0,
                step=1.0,
                key="matter_sample_volume"
            )

            calculated_density = sample_mass / sample_volume

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Calculated Density",
                    f"{calculated_density:.2f} g/mL"
                )

            with col2:
                st.metric(
                    "Sample Mass",
                    f"{sample_mass:.2f} g"
                )

            if calculated_density < 1.0:
                st.success(
                    "Prediction: The sample will generally float "
                    "in water."
                )
            elif calculated_density > 1.0:
                st.warning(
                    "Prediction: The sample will generally sink "
                    "in water."
                )
            else:
                st.info(
                    "Prediction: The sample has approximately "
                    "the same density as water."
                )

            st.divider()

            st.markdown("**Experiment 2: Water Displacement Calculator**")

            st.write("""
            Use the initial and final water levels to calculate
            the volume of an irregular object.
            """)

            initial_water = st.number_input(
                "Initial water level (mL)",
                min_value=0.0,
                max_value=1000.0,
                value=20.0,
                step=1.0,
                key="matter_initial_water"
            )

            final_water = st.number_input(
                "Final water level (mL)",
                min_value=0.0,
                max_value=1000.0,
                value=40.0,
                step=1.0,
                key="matter_final_water"
            )

            displaced_volume = final_water - initial_water

            if displaced_volume > 0:
                st.metric(
                    "Object Volume",
                    f"{displaced_volume:.2f} mL"
                )
            elif displaced_volume == 0:
                st.info(
                    "The water level has not changed. "
                    "Check your measurements."
                )
            else:
                st.warning(
                    "The final water level cannot be lower than "
                    "the initial level for this calculation."
                )

            st.divider()

            st.markdown("**Experiment 3: Particle State Explorer**")

            st.write("""
            Explore how particle arrangement and motion differ
            between solids, liquids, and gases.
            """)

            selected_state = st.selectbox(
                "Choose a state of matter:",
                ["Solid", "Liquid", "Gas"],
                key="matter_state_choice"
            )

            state_information = {
                "Solid": {
                    "description": (
                        "Particles are tightly packed in fixed "
                        "positions and vibrate in place."
                    ),
                    "shape": "Definite",
                    "volume": "Definite",
                    "motion": "Vibrate in place",
                    "diagram": """
                    o o o o
                    o o o o
                    o o o o
                    """
                },
                "Liquid": {
                    "description": (
                        "Particles are close together but can "
                        "slide past one another."
                    ),
                    "shape": "Takes container's shape",
                    "volume": "Definite",
                    "motion": "Slide and flow",
                    "diagram": """
                    o  oo
                    oo o o
                    o oo o
                    """
                },
                "Gas": {
                    "description": (
                        "Particles are far apart and move rapidly "
                        "in random directions."
                    ),
                    "shape": "Fills container",
                    "volume": "Indefinite",
                    "motion": "Rapid random movement",
                    "diagram": """
                    o        o

                         o

                    o             o
                    """
                }
            }

            state_info = state_information[selected_state]

            st.markdown(f"### {selected_state}")

            st.code(state_info["diagram"])

            st.write(state_info["description"])

            st.write(
                f"**Shape:** {state_info['shape']}"
            )

            st.write(
                f"**Volume:** {state_info['volume']}"
            )

            st.write(
                f"**Particle Motion:** {state_info['motion']}"
            )

            st.caption(
                "This is a simplified educational model, not "
                "a real-time molecular simulation."
            )

            st.divider()

            st.markdown("**Additional Interactive Resources**")

            st.markdown(
                "[PhET States of Matter: Basics]"
                "(https://www.google.com/goto?url=CAESeAHEIkXXpVkRNLJ1qgMW25900gdJyIIvI_dV6pmKn9AF9E_Xz54_v1Rg3o9Nnzv2OXMx6v6yNNCD1FrpyZI1aBQ22CvhesXDiw4v0Hv30palZ_6WV_yPUNCX5MLYdiv8YILy9b_3J9l5bBdh6-82lS4NEYxayCq07g)"
            )

            st.markdown(
                "[PhET Density Simulator]"
                "(https://www.google.com/goto?url=CAESaAHEIkXX0_OLqk3dna35M9yVD9nnBZZNNg6gW8DeS267jBhygyJ2P9DtWBYbtBqiaFsecfzhdyHAzVId6lgI3uaDNk7-NosbDhVsuem4kS3lFxs0CiB-Iam6DxrLjMyn-jU_OypPGJa-)"
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write(
                "Test your understanding of matter, its properties, "
                "states, and density."
            )

            q1 = st.radio(
                "1. Which of the following is a chemical property "
                "of iron?",
                [
                    "A) Iron has a density of 7.87 g/cm3.",
                    "B) Iron melts at 1,538 degrees Celsius.",
                    "C) Iron reacts with oxygen and moisture to form rust.",
                    "D) Iron is a shiny, gray solid at room temperature."
                ],
                key="matter_q1"
            )

            q2 = st.radio(
                "2. What happens to particles when a liquid boils "
                "into a gas?",
                [
                    "A) They become motionless and tightly packed.",
                    "B) They move faster and spread farther apart.",
                    "C) They stop moving completely.",
                    "D) They change into different chemical elements."
                ],
                key="matter_q2"
            )

            q3 = st.radio(
                "3. A metal sample has a mass of 54.0 g. Its volume "
                "is 20.0 mL. What is its density, and will it sink "
                "or float in water?",
                [
                    "A) 0.37 g/mL, it will float.",
                    "B) 2.70 g/mL, it will sink.",
                    "C) 1.00 g/mL, it will float.",
                    "D) 20.0 g/mL, it will sink."
                ],
                key="matter_q3"
            )

            if st.button(
                "Submit Answers",
                key="matter_submit"
            ):

                score = 0

                if q1.startswith(
                    "C) Iron reacts with oxygen"
                ):
                    score += 1

                if q2.startswith(
                    "B) They move faster"
                ):
                    score += 1

                if q3.startswith(
                    "B) 2.70 g/mL"
                ):
                    score += 1

                st.session_state.matter_score = score

            if "matter_score" in st.session_state:

                score = st.session_state.matter_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You understand the properties "
                        "and states of matter."
                    )
                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )
                else:
                    st.warning(
                        "Keep studying and try the knowledge check again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: C)** Iron reacts with oxygen and
                    moisture to form rust. This is a chemical property
                    because a new substance is produced.

                    **Question 2: B)** Particles absorb thermal energy,
                    move faster, and spread farther apart. Boiling is
                    a physical change because the chemical identity
                    remains unchanged.

                    **Question 3: B)** 2.70 g/mL, and the metal sinks.

                    Volume = 40.0 - 20.0 = 20.0 mL.

                    Density = 54.0 / 20.0 = 2.70 g/mL.

                    Since 2.70 g/mL is greater than the density of
                    water (approximately 1.0 g/mL), the sample sinks.
                    """)

        elif lesson == "Introduction to Chemical Reactions":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            A chemical reaction is a process in which one or more
            starting substances are transformed into completely
            new substances with different chemical and physical
            properties.

            During a chemical reaction, existing chemical bonds
            break, atoms rearrange into new combinations, and
            new chemical bonds form.

            No atoms are created or destroyed during an ordinary
            chemical reaction. They are simply reorganized into
            new molecules or compounds.

            Examples of chemical reactions include:
            - Iron rusting.
            - Wood burning.
            - Food being digested.
            - Baking soda reacting with vinegar.
            """)

            st.info(
                "A chemical reaction changes how atoms are connected, "
                "producing new substances while conserving the atoms."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.markdown("**Reactants**")

            st.write("""
            Reactants are the starting substances that enter a
            chemical reaction.

            They are written on the left side of a chemical equation.
            """)

            st.markdown("**Products**")

            st.write("""
            Products are the new substances formed as a result
            of a chemical reaction.

            They are written on the right side of a chemical equation.
            """)

            st.code("""
            Reactants  --->  Products
            """)

            st.markdown("**Breaking and Forming Chemical Bonds**")

            st.write("""
            During a chemical reaction:

            - Breaking existing chemical bonds requires energy.
            - Forming new chemical bonds releases energy.

            The overall reaction may absorb or release energy,
            depending on the balance between these processes.
            """)

            st.markdown("**Law of Conservation of Mass**")

            st.write("""
            The Law of Conservation of Mass states that matter
            cannot be created or destroyed in a chemical reaction.

            In a closed system, the total mass of the reactants
            equals the total mass of the products.
            """)

            st.latex(
                r"\text{Mass of Reactants} = "
                r"\text{Mass of Products}"
            )

            st.markdown("**Signs of a Chemical Change**")

            reaction_signs = {
                "Sign": [
                    "Gas Production",
                    "Color Change",
                    "Precipitate Formation",
                    "Temperature or Light Change",
                    "Odor Change"
                ],
                "What Happens": [
                    "A new gas is produced.",
                    "A new substance with a different color appears.",
                    "An insoluble solid forms when substances mix.",
                    "Energy is absorbed or released.",
                    "New substances produce a different smell."
                ],
                "Example": [
                    "Baking soda and vinegar producing CO2.",
                    "Iron rusting or an apple browning.",
                    "An insoluble solid forming in a solution.",
                    "Wood burning or a glow stick lighting up.",
                    "Milk souring or food cooking."
                ]
            }

            st.table(reaction_signs)

            st.warning(
                "These signs can suggest a chemical reaction, "
                "but no single sign always proves that one occurred. "
                "Additional evidence may be needed."
            )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.markdown("**General Chemical Equation**")

            st.latex(
                r"\text{Reactants} \longrightarrow \text{Products}"
            )

            st.write("""
            The arrow means that the reactants produce the products.
            """)

            st.markdown("**Conservation of Mass**")

            st.latex(
                r"\text{Total Mass}_{\text{reactants}} = "
                r"\text{Total Mass}_{\text{products}}"
            )

            st.markdown("**Balancing Chemical Equations**")

            st.write("""
            A balanced chemical equation contains the same number
            of atoms of every element on both sides.

            Coefficients are placed before chemical formulas to
            balance the number of atoms.

            Never change the subscripts when balancing an equation.
            Changing a subscript changes the identity of the substance.
            """)

            st.markdown("**Example 1: Formation of Water**")

            st.latex(
                r"2H_2 + O_2 \longrightarrow 2H_2O"
            )

            st.write("""
            Reactant side:
            - Hydrogen: 4 atoms
            - Oxygen: 2 atoms

            Product side:
            - Hydrogen: 4 atoms
            - Oxygen: 2 atoms
            """)

            st.markdown("**Example 2: Combustion of Methane**")

            st.latex(
                r"CH_4 + 2O_2 \longrightarrow CO_2 + 2H_2O"
            )

            st.write("""
            Reactant side:
            - Carbon: 1 atom
            - Hydrogen: 4 atoms
            - Oxygen: 4 atoms

            Product side:
            - Carbon: 1 atom
            - Hydrogen: 4 atoms
            - Oxygen: 4 atoms
            """)

            st.success(
                "Both equations are balanced because each element "
                "has the same number of atoms on both sides."
            )

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Chemical reactions rearrange existing atoms into
            new combinations. The atoms themselves are conserved.
            """)

            st.markdown("**Before the Reaction: Reactants**")

            st.code("""
            Hydrogen:       H-H     H-H

            Oxygen:                 O=O
            """)

            st.write("""
            There are two hydrogen molecules and one oxygen molecule.

            Total:
            - 4 hydrogen atoms.
            - 2 oxygen atoms.
            """)

            st.markdown("**During the Reaction: Bond Rearrangement**")

            st.code("""
            H-H bonds break.
            O=O bond breaks.

            Atoms rearrange and new bonds form.
            """)

            st.write("""
            The original bonds are broken and the atoms form
            new combinations.
            """)

            st.markdown("**After the Reaction: Products**")

            st.code("""
            Water molecule:      H-O-H

            Water molecule:      H-O-H
            """)

            st.write("""
            Two water molecules are produced.

            Total:
            - 4 hydrogen atoms.
            - 2 oxygen atoms.
            """)

            st.info(
                "The number of hydrogen and oxygen atoms is identical "
                "before and after the reaction."
            )

            st.caption(
                "Simplified representation of water formation. "
                "The actual water molecule has a bent molecular shape."
            )

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("5. Interactive Laboratory: Reaction Explorer")

            st.markdown("**Experiment 1: Balance a Chemical Equation**")

            st.write("""
            Adjust the coefficients to balance the chemical equation
            for the formation of water.
            """)

            hydrogen_coefficient = st.number_input(
                "Coefficient of H2",
                min_value=1,
                max_value=10,
                value=2,
                step=1,
                key="reaction_h2_coefficient"
            )

            oxygen_coefficient = st.number_input(
                "Coefficient of O2",
                min_value=1,
                max_value=10,
                value=1,
                step=1,
                key="reaction_o2_coefficient"
            )

            water_coefficient = st.number_input(
                "Coefficient of H2O",
                min_value=1,
                max_value=10,
                value=2,
                step=1,
                key="reaction_h2o_coefficient"
            )

            st.markdown("**Your equation:**")

            st.latex(
                rf"{hydrogen_coefficient}H_2 + "
                rf"{oxygen_coefficient}O_2 "
                rf"\longrightarrow "
                rf"{water_coefficient}H_2O"
            )

            reactant_hydrogen = hydrogen_coefficient * 2
            reactant_oxygen = oxygen_coefficient * 2

            product_hydrogen = water_coefficient * 2
            product_oxygen = water_coefficient

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Reactant Side**")
                st.write(f"Hydrogen: {reactant_hydrogen}")
                st.write(f"Oxygen: {reactant_oxygen}")

            with col2:
                st.markdown("**Product Side**")
                st.write(f"Hydrogen: {product_hydrogen}")
                st.write(f"Oxygen: {product_oxygen}")

            equation_balanced = (
                reactant_hydrogen == product_hydrogen
                and reactant_oxygen == product_oxygen
            )

            if equation_balanced:
                st.success(
                    "The equation is balanced! Both sides contain "
                    "the same number of hydrogen and oxygen atoms."
                )
            else:
                st.warning(
                    "The equation is not balanced yet. Adjust the "
                    "coefficients until both atom counts match."
                )

            st.caption(
                "The simplest whole-number coefficients are "
                "2H2 + O2 -> 2H2O."
            )

            st.divider()

            st.markdown("**Experiment 2: Atom Conservation Checker**")

            st.write("""
            Compare the number of atoms before and after a reaction
            to see whether matter is conserved.
            """)

            conservation_reaction = st.selectbox(
                "Choose a reaction:",
                [
                    "Formation of Water",
                    "Combustion of Methane",
                    "Formation of Sodium Chloride"
                ],
                key="conservation_reaction_choice"
            )

            reaction_examples = {
                "Formation of Water": {
                    "equation": "2H2 + O2 -> 2H2O",
                    "reactants": {
                        "Hydrogen": 4,
                        "Oxygen": 2
                    },
                    "products": {
                        "Hydrogen": 4,
                        "Oxygen": 2
                    }
                },
                "Combustion of Methane": {
                    "equation": "CH4 + 2O2 -> CO2 + 2H2O",
                    "reactants": {
                        "Carbon": 1,
                        "Hydrogen": 4,
                        "Oxygen": 4
                    },
                    "products": {
                        "Carbon": 1,
                        "Hydrogen": 4,
                        "Oxygen": 4
                    }
                },
                "Formation of Sodium Chloride": {
                    "equation": "2Na + Cl2 -> 2NaCl",
                    "reactants": {
                        "Sodium": 2,
                        "Chlorine": 2
                    },
                    "products": {
                        "Sodium": 2,
                        "Chlorine": 2
                    }
                }
            }

            selected_reaction = reaction_examples[
                conservation_reaction
            ]

            st.code(selected_reaction["equation"])

            conservation_data = {
                "Element": list(
                    selected_reaction["reactants"].keys()
                ),
                "Reactant Atoms": list(
                    selected_reaction["reactants"].values()
                ),
                "Product Atoms": list(
                    selected_reaction["products"].values()
                )
            }

            st.table(conservation_data)

            if (
                selected_reaction["reactants"]
                == selected_reaction["products"]
            ):
                st.success(
                    "Conservation verified: Every element has the "
                    "same number of atoms on both sides."
                )

            st.divider()

            st.markdown("**Experiment 3: Conservation of Mass Calculator**")

            st.write("""
            Enter the total mass of the reactants and the known
            mass of one product to calculate the missing product mass.
            """)

            total_reactant_mass = st.number_input(
                "Total reactant mass (g)",
                min_value=0.0,
                max_value=10000.0,
                value=80.0,
                step=1.0,
                key="reaction_total_mass"
            )

            known_product_mass = st.number_input(
                "Known product mass (g)",
                min_value=0.0,
                max_value=10000.0,
                value=44.0,
                step=1.0,
                key="reaction_known_product_mass"
            )

            missing_product_mass = (
                total_reactant_mass - known_product_mass
            )

            if missing_product_mass >= 0:
                st.metric(
                    "Missing Product Mass",
                    f"{missing_product_mass:.2f} g"
                )

                st.caption(
                    "Assuming these are the only two product masses "
                    "and the reaction occurs in a closed system."
                )
            else:
                st.warning(
                    "The known product mass cannot exceed the "
                    "total reactant mass in this example."
                )

            st.divider()

            st.markdown("**Additional Interactive Resource**")

            st.markdown(
                "[PhET Reactants, Products and Leftovers Simulator]"
                "(https://www.google.com/goto?url=CAESgQEBxCJF19J6RBX3q45rrLww9MdwyIE3X5UH-33Awf8uzXDgTXa8whOezBs0yJrHHiAarMHPWv7ksKhkMFL3RGAYAt3xg_g6rK5iP7_aWsslcvYxhRBHSppQ7k0mmFdWOVnIyAi6dr9173UOCDDltDR3VYUrUgks0uoQ8tKpa8MVOFI)"
            )

            st.caption(
                "The built-in activities work inside ScienceLab. "
                "The PhET simulator is an additional external resource."
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write(
                "Test your understanding of chemical reactions, "
                "reactants, products, and conservation of mass."
            )

            q1 = st.radio(
                "1. In the equation C + O2 -> CO2, "
                "which substances are the reactants?",
                [
                    "A) CO2 only",
                    "B) C and O2",
                    "C) O2 and CO2",
                    "D) C only"
                ],
                key="reaction_q1"
            )

            q2 = st.number_input(
                "2. A reaction uses 16.0 g of methane and 64.0 g "
                "of oxygen. It produces 44.0 g of carbon dioxide "
                "and an unknown mass of water. How many grams "
                "of water are formed?",
                min_value=0.0,
                max_value=200.0,
                value=0.0,
                step=1.0,
                key="reaction_q2"
            )

            st.markdown(
                "**3. Balance the equation below by selecting "
                "the correct coefficients.**"
            )

            st.latex(
                r"\_\ Na + Cl_2 \longrightarrow \_\ NaCl"
            )

            q3 = st.radio(
                "Which coefficients balance the equation?",
                [
                    "A) 1, 1, 1",
                    "B) 2, 1, 2",
                    "C) 1, 2, 2",
                    "D) 2, 2, 1"
                ],
                key="reaction_q3"
            )

            if st.button(
                "Submit Answers",
                key="reaction_submit"
            ):

                score = 0

                if q1 == "B) C and O2":
                    score += 1

                if abs(q2 - 36.0) <= 0.1:
                    score += 1

                if q3 == "B) 2, 1, 2":
                    score += 1

                st.session_state.reaction_score = score

            if "reaction_score" in st.session_state:

                score = st.session_state.reaction_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You answered all three "
                        "questions correctly."
                    )
                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )
                else:
                    st.warning(
                        "Keep studying chemical reactions and "
                        "try the knowledge check again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: B) C and O2.**

                    Reactants are the starting substances on the
                    left side of a chemical equation.

                    **Question 2: 36.0 g of water.**

                    Total reactant mass:

                    16.0 g + 64.0 g = 80.0 g

                    Missing water mass:

                    80.0 g - 44.0 g = 36.0 g

                    **Question 3: B) 2, 1, 2.**

                    Balanced equation:

                    2Na + Cl2 -> 2NaCl

                    Reactants:
                    - Sodium: 2 atoms
                    - Chlorine: 2 atoms

                    Products:
                    - Sodium: 2 atoms
                    - Chlorine: 2 atoms

                    Both sides contain equal numbers of each atom.
                    """)

        else:
            st.info(
                "The educational content for this lesson is currently "
                "being developed."
            )

# ==========================================
# BIOLOGY LAB
# ==========================================

elif st.session_state.page == "Biology Lab":

    biology_lessons = [
        "Cell Structure and Organelles",
        "Human Body Systems",
        "Ecosystems and Biodiversity",
        "Basic Biological Processes"
    ]

    # SHOW BIOLOGY LESSON CARDS
    if st.session_state.selected_lesson is None:

        st.title("Biology Lab")

        st.write(
            "Explore living organisms, cells, "
            "human body systems, and ecosystems."
        )

        st.divider()

        col1, col2 = st.columns(2)

        for index, lesson in enumerate(biology_lessons):

            current_col = col1 if index % 2 == 0 else col2

            with current_col:

                with st.container(border=True):

                    st.subheader(lesson)

                    st.write(
                        "Explore biological concepts, "
                        "scientific explanations, and interactive activities."
                    )

                    if st.button(
                        "Explore Lesson →",
                        key=f"biology_lesson_{index}",
                        use_container_width=True
                    ):

                        st.session_state.selected_lesson = lesson
                        st.rerun()

    # SHOW INDIVIDUAL BIOLOGY LESSON PAGE
    else:

        lesson = st.session_state.selected_lesson

        if st.button("← Back to Biology Lab"):
            st.session_state.selected_lesson = None
            st.rerun()

        elif lesson == "Cell Structure and Organelles":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            A cell is the smallest structural and functional unit
            of all living organisms.

            Every living thing, from single-celled bacteria to
            complex plants and animals, is composed of one or
            more cells.

            Cells are considered the basic units of life because
            they carry out essential life processes, including:

            - Metabolism: converting nutrients into usable energy.
            - Response: reacting to changes in the environment.
            - Homeostasis: maintaining stable internal conditions.
            - Reproduction: producing new cells.

            Cells contain specialized structures called organelles.
            Each organelle performs specific functions that help
            the cell survive and operate.
            """)

            st.info(
                "The cell is the basic unit of life because it is "
                "the smallest unit capable of carrying out essential "
                "life processes."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.write("""
            Eukaryotic cells are found in plants, animals, fungi,
            and protists.

            They contain specialized internal compartments called
            organelles, suspended in a jelly-like fluid called
            the cytoplasm.
            """)

            st.markdown("**Cell Organelles and Their Functions**")

            organelles = {
                "Organelle": [
                    "Cell Membrane",
                    "Cytoplasm",
                    "Nucleus",
                    "Mitochondria",
                    "Ribosomes",
                    "Rough Endoplasmic Reticulum",
                    "Smooth Endoplasmic Reticulum",
                    "Golgi Apparatus",
                    "Lysosomes",
                    "Peroxisomes"
                ],
                "Structure and Function": [
                    "A flexible, semipermeable membrane that controls "
                    "what enters and exits the cell.",
                    "A jelly-like fluid that suspends organelles and "
                    "is the site of many metabolic reactions.",
                    "Contains DNA and directs cell activities, "
                    "growth, and reproduction.",
                    "Perform cellular respiration and produce ATP, "
                    "usable chemical energy for the cell.",
                    "Assemble amino acids to produce proteins.",
                    "Contains ribosomes and helps synthesize and "
                    "fold proteins.",
                    "Synthesizes lipids and helps detoxify harmful "
                    "substances.",
                    "Modifies, sorts, and packages proteins and "
                    "lipids into vesicles.",
                    "Contain digestive enzymes that break down "
                    "cellular waste and worn-out organelles.",
                    "Help break down certain substances and "
                    "participate in cellular detoxification."
                ]
            }

            st.table(organelles)

            st.markdown("**Important Relationships Between Organelles**")

            st.write("""
            Organelles often work together rather than performing
            their functions independently.

            For example:

            1. The nucleus contains DNA with instructions for
               producing proteins.
            2. Ribosomes assemble proteins.
            3. The rough ER helps process and transport proteins.
            4. The Golgi apparatus modifies, sorts, and packages
               proteins.
            5. Vesicles transport the packaged materials to their
               destinations.
            """)

            st.markdown("**Plant Cells vs. Animal Cells**")

            cell_comparison = {
                "Feature": [
                    "Cell Wall",
                    "Chloroplasts",
                    "Vacuole",
                    "Lysosomes and Centrioles",
                    "Overall Shape"
                ],
                "Plant Cell": [
                    "Present. Rigid layer made of cellulose.",
                    "Present. Contain chlorophyll.",
                    "Usually one large central vacuole.",
                    "Lysosomes are less prominent; centrioles are "
                    "generally absent in most higher plants.",
                    "Often rigid and rectangular or polygonal."
                ],
                "Animal Cell": [
                    "Absent.",
                    "Absent.",
                    "Small temporary vacuoles may be present.",
                    "Lysosomes and centrioles are present.",
                    "Flexible, rounded, or irregular."
                ],
                "Primary Function": [
                    "Provides structural support and protection.",
                    "Captures sunlight for photosynthesis.",
                    "Stores water, nutrients, and waste.",
                    "Lysosomes digest waste; centrioles help organize "
                    "spindle fibers during cell division.",
                    "Cell shape is influenced by its structures."
                ]
            }

            st.table(cell_comparison)

            st.warning(
                "Plant and animal cells share many organelles, "
                "but their structures differ according to their "
                "functions."
            )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.write("""
            Microscopes allow scientists to observe cells and
            organelles that are too small to see with the naked eye.

            Magnification describes how many times larger an
            image appears compared with the actual specimen.
            """)

            st.markdown("**Magnification Formula**")

            st.latex(
                r"M = \frac{I}{A}"
            )

            st.write("""
            M = Magnification
            I = Image size
            A = Actual specimen size
            """)

            st.markdown("**Actual Specimen Size**")

            st.latex(
                r"A = \frac{I}{M}"
            )

            st.markdown("**Image Size**")

            st.latex(
                r"I = A \times M"
            )

            st.markdown("**Important Unit Conversions**")

            st.latex(
                r"1\text{ mm} = 1{,}000\text{ µm}"
            )

            st.latex(
                r"1\text{ µm} = 1{,}000\text{ nm}"
            )

            st.info(
                "Image size and actual size must use the same unit "
                "before calculating magnification or specimen size."
            )

            st.markdown("**Worked Example**")

            st.write("""
            A human cheek cell appears 24 mm wide under a microscope
            with a magnification of 400x.

            Step 1: Convert millimeters into micrometers.

            24 × 1,000 = 24,000 µm

            Step 2: Calculate actual size.

            Actual size = Image size / Magnification

            24,000 / 400 = 60 µm
            """)

            st.success(
                "The actual width of the cheek cell is 60 µm."
            )

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Plant and animal cells share several important
            organelles, but plant cells also contain structures
            that help them support themselves and perform
            photosynthesis.
            """)

            st.markdown("**Animal Cell: Simplified Diagram**")

            st.code("""
                  ANIMAL CELL

              ______________________
             /                      \\
            |      __________        |
            |     | Nucleus  |       |
            |     |__________|       |
            |                        |
            |   (M) Mitochondrion     |
            |                        |
            |   ~~~ Rough ER         |
            |                        |
            |   [G] Golgi Apparatus   |
            |                        |
            |   . . Ribosomes         |
            |                        |
            |      Cytoplasm          |
             \\______________________/

               Outer Cell Membrane
            """)

            st.markdown("**Plant Cell: Simplified Diagram**")

            st.code("""
                    PLANT CELL

             +========================+
             |      Cell Wall         |
             |  +------------------+  |
             |  |                  |  |
             |  |   [Nucleus]      |  |
             |  |                  |  |
             |  |  +------------+  |  |
             |  |  |  Central   |  |  |
             |  |  |  Vacuole   |  |  |
             |  |  +------------+  |  |
             |  |                  |  |
             |  |  (C) Chloroplast |  |
             |  |  (M) Mitochondrion| |
             |  |                  |  |
             |  +------------------+  |
             +========================+

                  Cell Membrane
            """)

            st.caption(
                "These are simplified educational diagrams, "
                "not drawings to scale."
            )

            st.markdown("**Shared Structures**")

            st.write("""
            Both plant and animal cells contain:

            - Cell membrane.
            - Cytoplasm.
            - Nucleus.
            - Mitochondria.
            - Ribosomes.
            - Endoplasmic reticulum.
            - Golgi apparatus.
            """)

            st.markdown("**Structures Especially Associated with Plant Cells**")

            st.write("""
            - Cell wall: provides support and protection.
            - Chloroplasts: capture sunlight for photosynthesis.
            - Large central vacuole: stores water and helps maintain
              internal pressure.
            """)

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader("5. Interactive Laboratory: Cell Explorer")

            st.write("""
            Explore the structures of eukaryotic cells and
            investigate the functions of their organelles.
            """)

            st.markdown("**Experiment 1: Organelle Explorer**")

            organelle_information = {
                "Cell Membrane": (
                    "Controls what enters and exits the cell. "
                    "It helps maintain homeostasis."
                ),
                "Cytoplasm": (
                    "Suspends organelles and provides an environment "
                    "for many metabolic reactions."
                ),
                "Nucleus": (
                    "Contains DNA and directs many cell activities."
                ),
                "Mitochondria": (
                    "Carry out cellular respiration and produce ATP."
                ),
                "Ribosomes": (
                    "Build proteins by assembling amino acids."
                ),
                "Rough Endoplasmic Reticulum": (
                    "Helps produce and process proteins with "
                    "the help of attached ribosomes."
                ),
                "Smooth Endoplasmic Reticulum": (
                    "Produces lipids and helps detoxify substances."
                ),
                "Golgi Apparatus": (
                    "Modifies, sorts, and packages proteins and lipids."
                ),
                "Lysosomes": (
                    "Digest cellular waste and worn-out organelles."
                ),
                "Peroxisomes": (
                    "Help break down certain molecules and "
                    "participate in detoxification."
                ),
                "Cell Wall": (
                    "A rigid cellulose layer that supports and "
                    "protects plant cells."
                ),
                "Chloroplasts": (
                    "Contain chlorophyll and capture sunlight "
                    "for photosynthesis."
                ),
                "Central Vacuole": (
                    "Stores water and other materials and helps "
                    "maintain pressure inside plant cells."
                )
            }

            selected_organelle = st.selectbox(
                "Select an organelle to explore:",
                list(organelle_information.keys()),
                key="cell_selected_organelle"
            )

            st.markdown(f"**{selected_organelle}**")

            st.info(
                organelle_information[selected_organelle]
            )

            st.divider()

            st.markdown("**Experiment 2: Plant Cell or Animal Cell?**")

            cell_type = st.radio(
                "Select a cell type:",
                ["Plant Cell", "Animal Cell"],
                horizontal=True,
                key="cell_type_explorer"
            )

            if cell_type == "Plant Cell":

                st.success("Plant Cell Selected")

                st.write("""
                Structures to identify:

                - Cell wall.
                - Chloroplasts.
                - Large central vacuole.

                These structures help plant cells maintain
                their shape, store water, and perform photosynthesis.
                """)

            else:

                st.success("Animal Cell Selected")

                st.write("""
                Animal cells do not have a cell wall or chloroplasts.

                They have a flexible cell membrane and may contain
                small temporary vacuoles. Lysosomes and centrioles
                are commonly found in animal cells.
                """)

            st.divider()

            st.markdown("**Experiment 3: Microscope Magnification Calculator**")

            st.write("""
            Enter the image size and microscope magnification
            to calculate the actual size of a cell.
            """)

            image_size = st.number_input(
                "Image size (mm):",
                min_value=0.001,
                max_value=1000.0,
                value=24.0,
                step=1.0,
                key="cell_image_size"
            )

            magnification = st.number_input(
                "Total magnification (x):",
                min_value=1,
                max_value=100000,
                value=400,
                step=1,
                key="cell_magnification"
            )

            image_size_um = image_size * 1000

            actual_size_um = image_size_um / magnification

            st.metric(
                "Actual Cell Size",
                f"{actual_size_um:.2f} µm"
            )

            st.caption(
                "The calculator converts the image size from "
                "millimeters to micrometers before dividing "
                "by magnification."
            )

            st.divider()

            st.markdown("**Additional Interactive Resources**")

            st.write("""
            The following resources are suggested for further
            exploration:

            - Gurdon Institute 3D Cell Explorer.
            - CELLS alive! Interactive Eukaryotic Cell Model.

            Suggested activities:

            1. Inspect the nucleus, mitochondria, and Golgi apparatus.
            2. Compare plant and animal cell structures.
            3. Explore the relative sizes and locations of organelles.
            """)

            st.caption(
                "External resource names are provided for reference. "
                "The interactive activities above are built directly "
                "into ScienceLab."
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write("""
            Test your understanding of cell structures, organelles,
            and microscope magnification.
            """)

            q1 = st.radio(
                "1. Which organelle modifies, sorts, and packages "
                "proteins received from the endoplasmic reticulum?",
                [
                    "A) Ribosome",
                    "B) Mitochondrion",
                    "C) Golgi apparatus",
                    "D) Lysosome"
                ],
                key="cell_q1"
            )

            q2 = st.radio(
                "2. A student observes a cell with a rigid outer wall, "
                "green oval structures, and one large water-filled "
                "sac. What type of cell is it?",
                [
                    "A) Animal cell",
                    "B) Plant cell",
                    "C) Bacterial cell",
                    "D) Red blood cell"
                ],
                key="cell_q2"
            )

            st.markdown(
                "**Identify the three structures observed:**"
            )

            q2_structures = st.multiselect(
                "Select all three structures:",
                [
                    "Cell wall",
                    "Chloroplasts",
                    "Large central vacuole",
                    "Mitochondria",
                    "Ribosomes",
                    "Golgi apparatus"
                ],
                key="cell_q2_structures"
            )

            st.markdown(
                "**3. A human cheek cell appears 24 mm wide "
                "under a microscope at 400x magnification. "
                "Calculate its actual size in micrometers (µm).**"
            )

            q3 = st.number_input(
                "Actual cell size (µm):",
                min_value=0.0,
                max_value=10000.0,
                value=0.0,
                step=1.0,
                key="cell_q3"
            )

            if st.button(
                "Submit Answers",
                key="cell_submit"
            ):

                score = 0

                if q1 == "C) Golgi apparatus":
                    score += 1

                correct_structures = {
                    "Cell wall",
                    "Chloroplasts",
                    "Large central vacuole"
                }

                if (
                    q2 == "B) Plant cell"
                    and set(q2_structures) == correct_structures
                ):
                    score += 1

                if abs(q3 - 60.0) <= 0.1:
                    score += 1

                st.session_state.cell_score = score

            if "cell_score" in st.session_state:

                score = st.session_state.cell_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You understand cell structures "
                        "and microscope magnification."
                    )

                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )

                else:
                    st.warning(
                        "Keep reviewing the lesson and try again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: C) Golgi apparatus.**

                    The Golgi apparatus modifies, sorts, and packages
                    proteins into vesicles for transport.

                    **Question 2: B) Plant cell.**

                    The three structures are:

                    - Cell wall: provides structural support and
                      protection.
                    - Chloroplasts: contain chlorophyll and capture
                      sunlight for photosynthesis.
                    - Large central vacuole: stores water and helps
                      maintain internal pressure.

                    **Question 3: 60 µm.**

                    Step 1: Convert image size to micrometers.

                    24 mm × 1,000 = 24,000 µm

                    Step 2: Divide by magnification.

                    24,000 / 400 = 60 µm

                    The actual cheek cell size is 60 µm.
                    """)

        elif lesson == "Human Body Systems":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            Human body systems are organized groups of specialized
            organs, tissues, and cells that work together to perform
            biological functions necessary for survival.

            No single organ can keep the human body alive on its own.
            Body systems constantly communicate and cooperate to:

            - Deliver oxygen and nutrients.
            - Transport hormones and other substances.
            - Remove cellular waste.
            - Maintain stable internal conditions.
            - Respond to changes inside and outside the body.

            This ability to maintain a stable internal environment
            is called homeostasis.
            """)

            st.info(
                "The human body depends on the cooperation of its "
                "organ systems to maintain homeostasis and survive."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.write("""
            Each major body system has specialized organs and
            functions. Although each system has its own job,
            they work together to keep the body functioning.
            """)

            st.markdown("**Major Human Body Systems**")

            body_systems = {
                "Body System": [
                    "Digestive",
                    "Respiratory",
                    "Circulatory",
                    "Nervous",
                    "Skeletal",
                    "Muscular",
                    "Urinary",
                    "Reproductive"
                ],
                "Main Organs and Structures": [
                    "Mouth, esophagus, stomach, intestines, liver, "
                    "pancreas, gallbladder.",
                    "Nasal cavity, pharynx, larynx, trachea, bronchi, "
                    "lungs, alveoli, diaphragm.",
                    "Heart, arteries, veins, capillaries, blood.",
                    "Brain, spinal cord, peripheral nerves, "
                    "sensory organs.",
                    "Bones, cartilage, ligaments, joints.",
                    "Skeletal, smooth, and cardiac muscles; tendons.",
                    "Kidneys, ureters, urinary bladder, urethra.",
                    "Female: ovaries, fallopian tubes, uterus, vagina. "
                    "Male: testes, vas deferens, prostate, penis."
                ],
                "Primary Functions": [
                    "Breaks down food, absorbs nutrients, "
                    "and eliminates solid waste.",
                    "Brings oxygen into the body and removes "
                    "carbon dioxide.",
                    "Transports oxygen, nutrients, hormones, "
                    "and wastes through the blood.",
                    "Detects stimuli, processes information, "
                    "and coordinates body responses.",
                    "Supports the body, protects organs, stores "
                    "minerals, and produces blood cells.",
                    "Produces movement, maintains posture, moves "
                    "materials through organs, and generates heat.",
                    "Filters blood, forms urine, and regulates "
                    "water and electrolyte balance.",
                    "Produces reproductive cells and sex hormones "
                    "and enables reproduction."
                ]
            }

            st.table(body_systems)

            st.markdown("**How Body Systems Work Together**")

            st.markdown("**1. Oxygen Delivery**")

            st.write("""
            The respiratory system brings oxygen into the lungs.
            Oxygen passes from the alveoli into the blood, and
            the circulatory system transports it to muscles
            and other body tissues.
            """)

            st.markdown("**2. Energy and Nutrient Supply**")

            st.write("""
            The digestive system breaks down food and absorbs
            nutrients into the bloodstream.

            The circulatory system transports these nutrients
            to cells, where they are used for energy, growth,
            and repair.

            The urinary system filters certain wastes from
            the blood.
            """)

            st.markdown("**3. Movement and Exercise**")

            st.write("""
            The nervous system sends signals to skeletal muscles.
            Muscles contract and pull on bones to produce movement.

            During physical activity, the nervous system also
            helps increase heart rate and breathing rate so that
            more oxygen reaches active tissues.
            """)

            st.warning(
                "Body systems are interconnected. A change in one "
                "system can affect the activity of several others."
            )

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.write("""
            Physiologists use measurements and simple equations
            to study how the body functions.
            """)

            st.markdown("**Heart Rate (HR)**")

            st.write("""
            Heart rate is the number of heartbeats per minute,
            measured in beats per minute (bpm).
            """)

            st.latex(
                r"HR = \frac{\text{Number of Beats}}"
                r"{\text{Time in Seconds}} \times 60"
            )

            st.markdown("**Breathing Rate (RR)**")

            st.write("""
            Breathing rate is the number of complete breaths
            taken per minute. One breath includes one inhalation
            and one exhalation.
            """)

            st.latex(
                r"RR = \frac{\text{Number of Breaths}}"
                r"{\text{Time in Seconds}} \times 60"
            )

            st.markdown("**Cardiac Output (CO)**")

            st.write("""
            Cardiac output is the volume of blood pumped by
            the heart each minute.
            """)

            st.latex(
                r"CO = HR \times SV"
            )

            st.write("""
            HR = Heart rate (beats/min)
            SV = Stroke volume (mL/beat)
            CO = Cardiac output (mL/min)
            """)

            st.markdown("**Minute Ventilation**")

            st.write("""
            Minute ventilation is the total volume of air
            moved into and out of the lungs each minute.
            """)

            st.latex(
                r"\dot{V}_E = RR \times TV"
            )

            st.write("""
            RR = Breathing rate (breaths/min)
            TV = Tidal volume (mL/breath)
            VE = Minute ventilation (mL/min)
            """)

            st.markdown("**Worked Example**")

            st.write("""
            A student counts 32 heartbeats in 15 seconds.

            Heart rate = (32 / 15) × 60

            Heart rate = 128 bpm

            The student also takes 6 full breaths in 15 seconds.

            Breathing rate = (6 / 15) × 60

            Breathing rate = 24 breaths/min
            """)

            st.success(
                "The calculated heart rate is 128 bpm and "
                "the breathing rate is 24 breaths/min."
            )

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Anatomical diagrams help scientists understand where
            organs are located and how body systems connect.
            """)

            st.markdown("**Major Body Cavities**")

            st.code("""
                    HUMAN BODY

                    [ HEAD ]
                    +----------------+
                    |     Brain      |
                    | Cranial Cavity |
                    +----------------+
                           |
                    [ CHEST ]
                    +----------------+
                    |   Right Lung   |
                    |      Heart     |
                    |   Left Lung    |
                    | Thoracic Cavity|
                    +----------------+
                           |
                    [ ABDOMEN ]
                    +----------------+
                    |     Liver      |
                    |    Stomach     |
                    |    Kidneys     |
                    |   Intestines   |
                    | Abdominal Area |
                    +----------------+
                           |
                    [ PELVIS ]
                    +----------------+
                    | Urinary Bladder|
                    | Reproductive   |
                    |    Organs      |
                    | Pelvic Cavity  |
                    +----------------+

                    Spinal Cavity:
                    Contains the spinal cord.
            """)

            st.caption(
                "Simplified anatomical location diagram. "
                "It is not drawn to scale."
            )

            st.markdown("**Thoracic Cavity (Chest)**")

            st.write("""
            The thoracic cavity contains the heart and lungs.
            The heart is positioned between the lungs and is
            protected by the rib cage.
            """)

            st.markdown("**Abdominopelvic Cavity**")

            st.write("""
            This region contains organs such as the stomach,
            liver, intestines, kidneys, urinary bladder,
            and reproductive organs.
            """)

            st.markdown("**Cranial and Spinal Cavities**")

            st.write("""
            The cranial cavity protects the brain, while
            the spinal cavity protects the spinal cord.
            Both are enclosed by protective bone.
            """)

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader(
                "5. Interactive Laboratory: Human Body Explorer"
            )

            st.write("""
            Explore how different body systems function and
            cooperate to maintain the body's internal balance.
            """)

            st.markdown("**Experiment 1: Body System Explorer**")

            system_information = {
                "Digestive System": (
                    "Breaks down food and absorbs nutrients. "
                    "Its organs include the stomach and intestines."
                ),
                "Respiratory System": (
                    "Brings oxygen into the lungs and removes "
                    "carbon dioxide through gas exchange."
                ),
                "Circulatory System": (
                    "The heart pumps blood through blood vessels "
                    "to transport oxygen and nutrients."
                ),
                "Nervous System": (
                    "The brain, spinal cord, and nerves coordinate "
                    "body activities and responses."
                ),
                "Skeletal System": (
                    "Bones provide support, protect organs, "
                    "and help the body move."
                ),
                "Muscular System": (
                    "Muscles contract to produce movement, "
                    "maintain posture, and generate heat."
                ),
                "Urinary System": (
                    "The kidneys filter blood and help regulate "
                    "water and electrolyte balance."
                ),
                "Reproductive System": (
                    "Produces reproductive cells and hormones "
                    "and enables human reproduction."
                )
            }

            selected_system = st.selectbox(
                "Choose a body system:",
                list(system_information.keys()),
                key="human_selected_system"
            )

            st.markdown(f"**{selected_system}**")

            st.info(
                system_information[selected_system]
            )

            st.divider()

            st.markdown("**Experiment 2: Heart Rate Calculator**")

            st.write("""
            Enter the number of pulse beats counted and the
            number of seconds used to measure them.
            """)

            pulse_beats = st.number_input(
                "Number of heartbeats:",
                min_value=0,
                max_value=300,
                value=32,
                step=1,
                key="human_pulse_beats"
            )

            pulse_seconds = st.number_input(
                "Measurement time (seconds):",
                min_value=1,
                max_value=60,
                value=15,
                step=1,
                key="human_pulse_seconds"
            )

            heart_rate = (
                pulse_beats / pulse_seconds
            ) * 60

            st.metric(
                "Calculated Heart Rate",
                f"{heart_rate:.1f} bpm"
            )

            st.divider()

            st.markdown("**Experiment 3: Breathing Rate Calculator**")

            breaths = st.number_input(
                "Number of full breaths:",
                min_value=0,
                max_value=100,
                value=6,
                step=1,
                key="human_breaths"
            )

            breathing_seconds = st.number_input(
                "Measurement time (seconds):",
                min_value=1,
                max_value=60,
                value=15,
                step=1,
                key="human_breathing_seconds"
            )

            breathing_rate = (
                breaths / breathing_seconds
            ) * 60

            st.metric(
                "Calculated Breathing Rate",
                f"{breathing_rate:.1f} breaths/min"
            )

            st.caption(
                "These calculators demonstrate how rates are "
                "calculated. They are educational tools, not "
                "medical assessments."
            )

            st.divider()

            st.markdown("**Additional Interactive Resources**")

            st.write("""
            Suggested 3D anatomy resources:

            - BioDigital Human 3D Anatomy Explorer.
            - Zygote Body 3D Visualizer.

            Suggested activities:

            1. Compare the skeletal and muscular systems.
            2. Follow the pathway of food through the digestive system.
            3. Explore how the heart and lungs work together.
            """)

            st.caption(
                "The built-in explorers and calculators work "
                "inside ScienceLab. The 3D resources are additional "
                "external learning suggestions."
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write("""
            Test your understanding of human body systems
            and how they work together.
            """)

            q1 = st.radio(
                "1. Which two body systems work together most "
                "directly to bring oxygen into the body and "
                "deliver it to muscle cells?",
                [
                    "A) Digestive and Urinary systems",
                    "B) Respiratory and Circulatory systems",
                    "C) Skeletal and Integumentary systems",
                    "D) Nervous and Reproductive systems"
                ],
                key="human_q1"
            )

            q2 = st.radio(
                "2. How do the urinary and circulatory systems "
                "work together?",
                [
                    "A) The urinary system pumps blood to the heart.",
                    "B) The circulatory system carries blood to the "
                    "kidneys, which filter wastes and regulate fluids.",
                    "C) The urinary system produces oxygen.",
                    "D) The circulatory system digests food."
                ],
                key="human_q2"
            )

            st.markdown(
                "**3. Calculate the heart rate and breathing rate.**"
            )

            st.write("""
            A student counts 32 pulse beats in 15 seconds
            and takes 6 full breaths in 15 seconds.
            """)

            q3_heart = st.number_input(
                "Heart rate (bpm):",
                min_value=0.0,
                max_value=500.0,
                value=0.0,
                step=1.0,
                key="human_q3_heart"
            )

            q3_breathing = st.number_input(
                "Breathing rate (breaths/min):",
                min_value=0.0,
                max_value=200.0,
                value=0.0,
                step=1.0,
                key="human_q3_breathing"
            )

            if st.button(
                "Submit Answers",
                key="human_submit"
            ):

                score = 0

                if q1 == "B) Respiratory and Circulatory systems":
                    score += 1

                if q2.startswith("B)"):
                    score += 1

                if (
                    abs(q3_heart - 128.0) <= 0.1
                    and abs(q3_breathing - 24.0) <= 0.1
                ):
                    score += 1

                st.session_state.human_score = score

            if "human_score" in st.session_state:

                score = st.session_state.human_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You understand how human "
                        "body systems work together."
                    )

                elif score == 2:
                    st.info(
                        "Good work! Review the question you missed."
                    )

                else:
                    st.warning(
                        "Keep reviewing the lesson and try again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: B) Respiratory and Circulatory systems.**

                    The respiratory system brings oxygen into the
                    lungs. The circulatory system transports oxygen
                    through the blood to body tissues.

                    **Question 2: B.**

                    The circulatory system carries blood to the
                    kidneys. The urinary system filters wastes
                    and regulates water and electrolyte balance.

                    **Question 3:**

                    Heart rate:

                    (32 / 15) × 60 = 128 bpm

                    Breathing rate:

                    (6 / 15) × 60 = 24 breaths/min
                    """)

        elif lesson == "Ecosystems and Biodiversity":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            An ecosystem is a community of living organisms
            interacting with one another and with their
            nonliving physical environment, including air,
            water, soil, and sunlight.

            Biodiversity is the variety of life within an
            ecosystem. It includes:

            - Species diversity: the variety of different species.
            - Genetic diversity: variation within a species.
            - Ecosystem diversity: the variety of habitats
              and ecosystems.

            Biodiversity helps ecosystems remain stable and
            resilient. When several species perform similar
            ecological roles, an ecosystem may better withstand
            disturbances such as droughts, diseases, and storms.

            Healthy ecosystems also provide important benefits,
            including fertile soil, clean water, and balanced
            food webs.
            """)

            st.info(
                "Ecosystems depend on interactions between living "
                "organisms and their physical environment. "
                "Biodiversity helps support environmental balance."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.markdown("**Ecosystem Components**")

            st.markdown("**Biotic Factors**")

            st.write("""
            Biotic factors are the living or once-living parts
            of an ecosystem.

            Examples include plants, animals, fungi, bacteria,
            and fallen logs.
            """)

            st.markdown("**Abiotic Factors**")

            st.write("""
            Abiotic factors are the nonliving physical and
            chemical parts of an ecosystem.

            Examples include sunlight, temperature, water,
            soil minerals, wind, and pH.
            """)

            st.markdown("**Ecological Levels of Organization**")

            ecological_levels = {
                "Level": [
                    "Habitat",
                    "Population",
                    "Community",
                    "Ecosystem"
                ],
                "Description": [
                    "The natural physical environment where "
                    "an organism lives.",
                    "Individuals of the same species living "
                    "in the same area.",
                    "Different populations interacting "
                    "in a shared area.",
                    "A biological community together with "
                    "its abiotic environment."
                ]
            }

            st.table(ecological_levels)

            st.markdown("**Ecological Roles**")

            ecological_roles = {
                "Role": [
                    "Producers",
                    "Consumers",
                    "Decomposers"
                ],
                "Description": [
                    "Make their own food using sunlight "
                    "or chemical energy.",
                    "Obtain energy by eating other organisms.",
                    "Break down dead organic matter and "
                    "recycle nutrients."
                ],
                "Examples": [
                    "Grass, trees, algae",
                    "Rabbits, snakes, hawks",
                    "Fungi, bacteria"
                ]
            }

            st.table(ecological_roles)

            st.markdown("**Food Chains and Food Webs**")

            st.write("""
            A food chain shows one pathway through which
            energy moves between organisms.

            A food web connects several overlapping food chains
            and represents the more complex feeding relationships
            in an ecosystem.
            """)

            st.code("""
            SUN
              |
              v
            GRASS
              |
              v
            GRASSHOPPER
              |
              v
            FROG
              |
              v
            SNAKE
            """)

            st.caption(
                "Arrows point in the direction of energy transfer."
            )

            st.markdown("**Ecological Relationships**")

            ecological_relationships = {
                "Relationship": [
                    "Predation (+/-)",
                    "Competition (-/-)",
                    "Mutualism (+/+)",
                    "Commensalism (+/0)",
                    "Parasitism (+/-)"
                ],
                "Description": [
                    "One organism hunts and eats another.",
                    "Organisms compete for limited resources.",
                    "Both species benefit.",
                    "One species benefits while the other is unaffected.",
                    "A parasite benefits while harming its host."
                ],
                "Example": [
                    "Jaguar hunting a deer",
                    "Trees competing for sunlight",
                    "Bees pollinating flowers",
                    "Orchids growing on tree branches",
                    "Ticks feeding on a dog"
                ]
            }

            st.table(ecological_relationships)

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.write("""
            Ecologists use mathematical relationships to study
            population sizes, population changes, and energy
            transfer between trophic levels.
            """)

            st.markdown("**Population Density**")

            st.write("""
            Population density measures the number of individuals
            of a species per unit of area.
            """)

            st.latex(
                r"\text{Population Density} = \frac{N}{A}"
            )

            st.write("""
            N = Number of individuals
            A = Total area
            """)

            st.markdown("**Population Change**")

            st.write("""
            Population change depends on births, deaths,
            immigration, and emigration.
            """)

            st.latex(
                r"\Delta N = (B + I) - (D + E)"
            )

            st.write("""
            B = Births
            I = Immigration
            D = Deaths
            E = Emigration
            """)

            st.markdown("**Per Capita Growth Rate**")

            st.write("""
            Per capita growth rate measures the average
            population change per individual over a time interval.
            """)

            st.latex(
                r"r = \frac{\Delta N}{N_{\text{initial}}}"
            )

            st.markdown("**The 10% Energy Transfer Rule**")

            st.write("""
            On average, approximately 10% of the energy stored
            at one trophic level is transferred to the next.

            The remaining energy is used for life processes
            or released as heat.
            """)

            st.latex(
                r"E_{\text{next}} = E_{\text{current}} \times 0.10"
            )

            st.markdown("**Worked Example: Population Density**")

            st.write("""
            A reserve contains 400 deer and covers 25 km².

            Population density = 400 / 25

            Population density = 16 deer/km².
            """)

            st.markdown("**Worked Example: Population Change**")

            st.write("""
            A population experiences:

            - 65 births
            - 15 individuals immigrating
            - 30 deaths
            - 10 individuals emigrating

            Population change = (65 + 15) - (30 + 10)

            Population change = 40 individuals.

            If the initial population was 400:

            New population = 400 + 40 = 440 deer.
            """)

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.write("""
            Energy flows through an ecosystem from producers
            to consumers. Matter, unlike energy, is recycled
            through natural processes.
            """)

            st.markdown("**Energy Pyramid**")

            st.code("""
                    TERTIARY CONSUMERS
                          0.1%
                            |
                    SECONDARY CONSUMERS
                           1%
                            |
                    PRIMARY CONSUMERS
                           10%
                            |
                        PRODUCERS
                          100%
                            |
                           SUN
            """)

            st.caption(
                "Simplified energy pyramid. The percentages "
                "represent relative energy available at each "
                "trophic level."
            )

            st.markdown("**Food Web Connections**")

            st.code("""
                      GRASS
                     /     \\
                    v       v
                RABBIT   GRASSHOPPER
                    |        |
                    v        v
                  HAWK      FROG
                              |
                              v
                            SNAKE
                              |
                              v
                             HAWK
            """)

            st.caption(
                "Simplified example of overlapping feeding "
                "relationships. Arrows show energy transfer."
            )

            st.markdown("**Why Biodiversity Matters**")

            st.write("""
            Species in a food web are interconnected.

            If one species decreases, other organisms may
            experience changes in food availability and
            population size.

            For example, removing a major predator can allow
            herbivore populations to increase. This may cause
            excessive grazing and reduce plant populations.

            These changes can affect several other species
            throughout the ecosystem.
            """)

            st.warning(
                "Removing one species can cause changes throughout "
                "a food web. Ecosystem relationships are interconnected."
            )

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader(
                "5. Interactive Laboratory: Ecosystem Explorer"
            )

            st.write("""
            Investigate population density, population changes,
            and energy transfer through a food chain.
            """)

            st.markdown("**Experiment 1: Population Density Calculator**")

            population_size = st.number_input(
                "Number of individuals:",
                min_value=1,
                max_value=1000000,
                value=400,
                step=10,
                key="ecosystem_population"
            )

            habitat_area = st.number_input(
                "Area of ecosystem (km²):",
                min_value=0.1,
                max_value=1000000.0,
                value=25.0,
                step=1.0,
                key="ecosystem_area"
            )

            population_density = population_size / habitat_area

            st.metric(
                "Population Density",
                f"{population_density:.2f} individuals/km²"
            )

            st.divider()

            st.markdown("**Experiment 2: Population Change Calculator**")

            births = st.number_input(
                "Births:",
                min_value=0,
                max_value=100000,
                value=65,
                step=1,
                key="ecosystem_births"
            )

            immigration = st.number_input(
                "Immigration:",
                min_value=0,
                max_value=100000,
                value=15,
                step=1,
                key="ecosystem_immigration"
            )

            deaths = st.number_input(
                "Deaths:",
                min_value=0,
                max_value=100000,
                value=30,
                step=1,
                key="ecosystem_deaths"
            )

            emigration = st.number_input(
                "Emigration:",
                min_value=0,
                max_value=100000,
                value=10,
                step=1,
                key="ecosystem_emigration"
            )

            initial_population = st.number_input(
                "Initial population:",
                min_value=0,
                max_value=1000000,
                value=400,
                step=10,
                key="ecosystem_initial_population"
            )

            population_change = (
                births + immigration - deaths - emigration
            )

            new_population = (
                initial_population + population_change
            )

            st.metric(
                "Population Change",
                f"{population_change:+,} individuals"
            )

            st.metric(
                "New Population",
                f"{new_population:,} individuals"
            )

            if new_population < 0:
                st.warning(
                    "These inputs produce a negative population. "
                    "Review the values because a real population "
                    "cannot be negative."
                )

            st.divider()

            st.markdown("**Experiment 3: Energy Transfer Explorer**")

            starting_energy = st.number_input(
                "Starting energy (kJ):",
                min_value=1.0,
                max_value=1000000.0,
                value=10000.0,
                step=100.0,
                key="ecosystem_energy"
            )

            energy_producers = starting_energy
            energy_primary = energy_producers * 0.10
            energy_secondary = energy_primary * 0.10
            energy_tertiary = energy_secondary * 0.10

            st.write("Energy available at each trophic level:")

            energy_levels = {
                "Trophic Level": [
                    "Producers",
                    "Primary Consumers",
                    "Secondary Consumers",
                    "Tertiary Consumers"
                ],
                "Available Energy (kJ)": [
                    energy_producers,
                    energy_primary,
                    energy_secondary,
                    energy_tertiary
                ]
            }

            st.table(energy_levels)

            st.caption(
                "This is a simplified model using the average "
                "10% energy transfer rule."
            )

            st.divider()

            st.markdown("**Additional Interactive Resources**")

            st.write("""
            Suggested ecosystem simulations:

            - Annenberg Learner Ecology Lab Simulator.
            - NetLogo Rabbits, Grass, and Weeds Simulator.

            Suggested activities:

            1. Observe how rabbit and grass populations change.
            2. Investigate how resource availability affects populations.
            3. Explore how predators and prey influence one another.
            """)

            st.caption(
                "The calculators above run inside ScienceLab. "
                "The suggested simulations are additional "
                "external learning resources."
            )

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write("""
            Test your understanding of ecosystems,
            biodiversity, and population relationships.
            """)

            q1 = st.radio(
                "1. Why can an ecosystem with high biodiversity "
                "be more stable?",
                [
                    "A) High biodiversity eliminates all predators.",
                    "B) Consumers may have alternative food sources "
                    "if one species declines.",
                    "C) Abiotic factors never change.",
                    "D) Producers no longer need sunlight."
                ],
                key="ecosystem_q1"
            )

            q2 = st.radio(
                "2. A tapeworm benefits while living inside a "
                "mammal and absorbing its nutrients. What is "
                "this relationship?",
                [
                    "A) Mutualism",
                    "B) Commensalism",
                    "C) Parasitism"
                ],
                key="ecosystem_q2"
            )

            q2b = st.radio(
                "3. Clownfish receive protection from sea anemones "
                "and help defend them from certain predators. "
                "What is this relationship?",
                [
                    "A) Mutualism",
                    "B) Commensalism",
                    "C) Parasitism"
                ],
                key="ecosystem_q2b"
            )

            q2c = st.radio(
                "4. Barnacles attach to a whale to filter food "
                "without affecting the whale. What is this relationship?",
                [
                    "A) Mutualism",
                    "B) Commensalism",
                    "C) Parasitism"
                ],
                key="ecosystem_q2c"
            )

            st.markdown("**5. Population Calculation**")

            st.write("""
            A nature reserve covers 25 km² and has an initial
            population of 400 deer.

            During one year:

            - 65 deer are born.
            - 30 deer die.
            - 15 deer immigrate.
            - 10 deer emigrate.

            Calculate the initial population density and
            the new population size.
            """)

            q3_density = st.number_input(
                "Initial population density (deer/km²):",
                min_value=0.0,
                max_value=1000.0,
                value=0.0,
                step=1.0,
                key="ecosystem_q3_density"
            )

            q3_population = st.number_input(
                "New population size (deer):",
                min_value=0,
                max_value=100000,
                value=0,
                step=1,
                key="ecosystem_q3_population"
            )

            if st.button(
                "Submit Answers",
                key="ecosystem_submit"
            ):

                score = 0

                if q1.startswith("B)"):
                    score += 1

                if q2.startswith("C)"):
                    score += 1

                if q2b.startswith("A)"):
                    score += 1

                if q2c.startswith("B)"):
                    score += 1

                if (
                    abs(q3_density - 16.0) <= 0.1
                    and q3_population == 440
                ):
                    score += 1

                st.session_state.ecosystem_score = score

            if "ecosystem_score" in st.session_state:

                score = st.session_state.ecosystem_score

                st.metric(
                    "Your Score",
                    f"{score}/5"
                )

                if score == 5:
                    st.success(
                        "Excellent! You understand ecosystem "
                        "relationships and population dynamics."
                    )

                elif score >= 3:
                    st.info(
                        "Good work! Review the questions you missed."
                    )

                else:
                    st.warning(
                        "Review the lesson and try the knowledge "
                        "check again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: B.**

                    Diverse food webs can provide alternative
                    food sources when one species declines.

                    **Question 2: C) Parasitism.**

                    The tapeworm benefits while its host is harmed.

                    **Question 3: A) Mutualism.**

                    Both the clownfish and sea anemone benefit.

                    **Question 4: B) Commensalism.**

                    Barnacles benefit while the whale is generally
                    unaffected.

                    **Question 5: Population calculations.**

                    Initial density:

                    400 / 25 = 16 deer/km²

                    Population change:

                    (65 + 15) - (30 + 10) = 40 deer

                    New population:

                    400 + 40 = 440 deer.
                    """)

        elif lesson == "Basic Biological Processes":

            # ==========================================
            # 1. INTRODUCTION
            # ==========================================

            st.subheader("1. Introduction")

            st.write("""
            Biological processes are the chemical and physical
            activities that occur inside cells and organisms
            to maintain life.

            Examples include capturing energy, breaking down
            nutrients, transporting substances, growing,
            repairing tissues, and reproducing.

            Living organisms need a constant supply of energy
            and raw materials to:

            - Build and maintain cellular structures.
            - Repair damaged tissues.
            - Respond to environmental changes.
            - Maintain stable internal conditions.
            - Pass genetic information to the next generation.

            These coordinated processes allow living organisms
            to survive and function.
            """)

            st.info(
                "Biological processes work together to maintain "
                "life. Without them, cells cannot obtain energy, "
                "maintain internal balance, or reproduce."
            )

            st.divider()

            # ==========================================
            # 2. SCIENTIFIC THEORY
            # ==========================================

            st.subheader("2. Scientific Theory")

            st.write("""
            Five foundational biological processes help organisms
            obtain energy, maintain their cells, and survive.
            """)

            st.markdown("**1. Photosynthesis**")

            st.write("""
            Photosynthesis is the process by which plants,
            algae, and certain bacteria capture light energy
            and convert carbon dioxide and water into glucose
            and oxygen.

            In plants, this process occurs inside chloroplasts,
            which contain the green pigment chlorophyll.
            """)

            st.markdown("**2. Cellular Respiration**")

            st.write("""
            Cellular respiration breaks down glucose to release
            usable energy in the form of ATP.

            In eukaryotic cells, most aerobic respiration takes
            place in the mitochondria, although glycolysis
            begins in the cytoplasm.

            It produces carbon dioxide and water as byproducts.
            """)

            st.markdown("**3. Cell Division: Mitosis and Meiosis**")

            st.write("""
            Cell division produces new cells.

            Mitosis:
            - Produces two genetically similar daughter cells.
            - Supports growth and tissue repair.
            - Maintains the chromosome number of the parent cell.

            Meiosis:
            - Produces four genetically different haploid cells
              in the typical animal life cycle.
            - Reduces the chromosome number by half.
            - Produces gametes for sexual reproduction.
            """)

            st.markdown("**4. Transport of Substances**")

            st.write("""
            The plasma membrane controls the movement of
            substances into and out of cells.

            Passive Transport:
            - Moves substances from high to low concentration.
            - Does not require cellular ATP.
            - Includes diffusion and osmosis.

            Active Transport:
            - Moves substances against their concentration
              gradient.
            - Requires cellular energy, usually ATP.
            - Uses specialized membrane proteins.
            """)

            st.markdown("**5. Homeostasis**")

            st.write("""
            Homeostasis is the process by which organisms
            maintain relatively stable internal conditions.

            Examples include regulating:

            - Body temperature.
            - Blood glucose.
            - Water balance.
            - Internal pH.

            Negative feedback mechanisms help detect changes
            and activate responses that bring conditions
            back toward their normal ranges.
            """)

            st.markdown("**Comparison of Biological Processes**")

            process_comparison = {
                "Process": [
                    "Photosynthesis",
                    "Cellular Respiration",
                    "Cell Division",
                    "Membrane Transport",
                    "Homeostasis"
                ],
                "Primary Location": [
                    "Chloroplasts",
                    "Cytoplasm and mitochondria",
                    "Nucleus and cytoplasm",
                    "Plasma membrane",
                    "Cellular and organism level"
                ],
                "Energy Role": [
                    "Stores light energy in glucose.",
                    "Releases energy as ATP.",
                    "Requires energy for cell division.",
                    "Passive transport requires no ATP; "
                    "active transport uses energy.",
                    "Uses energy to regulate internal conditions."
                ],
                "Main Outcome": [
                    "Produces glucose and oxygen.",
                    "Provides energy for cellular activities.",
                    "Produces new cells.",
                    "Moves substances into and out of cells.",
                    "Maintains internal stability."
                ]
            }

            st.table(process_comparison)

            st.divider()

            # ==========================================
            # 3. KEY FORMULAS AND RELATIONSHIPS
            # ==========================================

            st.subheader("3. Key Formulas and Relationships")

            st.write("""
            Photosynthesis and cellular respiration are
            complementary processes. The products of one
            reaction serve as the reactants of the other.
            """)

            st.markdown("**Photosynthesis Equation**")

            st.latex(
                r"6CO_2 + 6H_2O "
                r"\xrightarrow{\text{Light Energy}} "
                r"C_6H_{12}O_6 + 6O_2"
            )

            st.write("""
            Carbon dioxide (CO2): Provides carbon atoms
            used to build glucose.

            Water (H2O): Supplies electrons and contributes
            to oxygen production.

            Glucose (C6H12O6): Stores chemical energy.

            Oxygen (O2): Released during the light-dependent
            reactions.
            """)

            st.markdown("**Aerobic Cellular Respiration Equation**")

            st.latex(
                r"C_6H_{12}O_6 + 6O_2 "
                r"\longrightarrow "
                r"6CO_2 + 6H_2O + \text{ATP}"
            )

            st.write("""
            Glucose: Provides the chemical energy source.

            Oxygen: Acts as the final electron acceptor
            in aerobic respiration.

            Carbon dioxide and water: Products of the process.

            ATP: Adenosine triphosphate, the molecule cells
            use to power many activities.
            """)

            st.markdown("**Relationship Between Both Processes**")

            st.code("""
            PHOTOSYNTHESIS
            CO2 + H2O + LIGHT
                    |
                    v
              GLUCOSE + O2
                    |
                    v
            CELLULAR RESPIRATION
              GLUCOSE + O2
                    |
                    v
                ATP + CO2 + H2O
            """)

            st.caption(
                "The equations show the overall relationship "
                "between photosynthesis and aerobic respiration."
            )

            st.divider()

            # ==========================================
            # 4. VISUAL LEARNING
            # ==========================================

            st.subheader("4. Visual Learning")

            st.markdown("**Stages of Photosynthesis**")

            st.write("""
            Photosynthesis occurs in two main stages inside
            the chloroplast.
            """)

            st.markdown("1. Light-Dependent Reactions")

            st.write("""
            Location: Thylakoid membranes.

            Chlorophyll absorbs light energy. Water is split,
            releasing oxygen and helping produce ATP and NADPH.
            """)

            st.markdown("2. Calvin Cycle")

            st.write("""
            Location: Stroma.

            The Calvin cycle uses carbon dioxide, ATP, and NADPH
            to produce molecules that can be used to build glucose.

            It does not directly require light, but it depends
            on products of the light-dependent reactions.
            """)

            st.code("""
            SUNLIGHT
                |
                v
            LIGHT-DEPENDENT REACTIONS
                |
                |-- Oxygen (O2)
                |-- ATP
                |-- NADPH
                |
                v
            CALVIN CYCLE
                |
                |-- Carbon dioxide (CO2)
                |
                v
            SUGARS
            """)

            st.divider()

            st.markdown("**Stages of Cellular Respiration**")

            st.write("""
            Cellular respiration has three major stages:
            """)

            respiration_stages = {
                "Stage": [
                    "Glycolysis",
                    "Krebs Cycle",
                    "Electron Transport Chain"
                ],
                "Location": [
                    "Cytoplasm",
                    "Mitochondrial matrix",
                    "Inner mitochondrial membrane"
                ],
                "Main Function": [
                    "Splits glucose into two pyruvate molecules "
                    "and produces a net 2 ATP.",
                    "Processes molecules derived from pyruvate, "
                    "releasing CO2 and producing electron carriers.",
                    "Uses electron carriers and oxygen to produce "
                    "most of the ATP."
                ]
            }

            st.table(respiration_stages)

            st.code("""
            GLUCOSE
                |
                v
            GLYCOLYSIS
                |
                v
            PYRUVATE
                |
                v
            KREBS CYCLE
                |
                v
            ELECTRON TRANSPORT CHAIN
                |
                v
              ATP
            """)

            st.caption(
                "The amount of ATP produced varies depending "
                "on the organism and cellular conditions."
            )

            st.divider()

            st.markdown("**Stages of Mitosis: PMAT**")

            mitosis_stages = {
                "Stage": [
                    "Interphase",
                    "Prophase",
                    "Metaphase",
                    "Anaphase",
                    "Telophase",
                    "Cytokinesis"
                ],
                "What Happens": [
                    "The cell grows and duplicates its DNA.",
                    "Chromosomes condense and the mitotic "
                    "spindle begins to form.",
                    "Chromosomes line up at the middle of the cell.",
                    "Sister chromatids separate toward opposite poles.",
                    "New nuclei form around the separated chromosomes.",
                    "The cytoplasm divides, producing two daughter cells."
                ]
            }

            st.table(mitosis_stages)

            st.code("""
            INTERPHASE
                |
                v
            PROPHASE
                |
                v
            METAPHASE
                |
                v
            ANAPHASE
                |
                v
            TELOPHASE
                |
                v
            CYTOKINESIS
                |
                v
            TWO DAUGHTER CELLS
            """)

            st.divider()

            # ==========================================
            # 5. INTERACTIVE LABORATORY
            # ==========================================

            st.subheader(
                "5. Interactive Laboratory: Photosynthesis Explorer"
            )

            st.write("""
            Investigate how light intensity, carbon dioxide
            availability, and temperature can affect the
            rate of photosynthesis.
            """)

            st.markdown("**Experiment: Adjust Environmental Conditions**")

            light_intensity = st.slider(
                "Light intensity (%)",
                min_value=0,
                max_value=100,
                value=70,
                key="process_light"
            )

            carbon_dioxide = st.slider(
                "Carbon dioxide availability (%)",
                min_value=0,
                max_value=100,
                value=60,
                key="process_co2"
            )

            temperature = st.slider(
                "Temperature (°C)",
                min_value=0,
                max_value=50,
                value=25,
                key="process_temperature"
            )

            # Simplified educational model:
            # Each factor can limit the photosynthesis rate.

            light_factor = light_intensity / 100
            co2_factor = carbon_dioxide / 100

            if temperature <= 10:
                temperature_factor = 0.25 + (
                    temperature / 10
                ) * 0.25

            elif temperature <= 30:
                temperature_factor = (
                    0.5 + (temperature - 10) / 20 * 0.5
                )

            else:
                temperature_factor = max(
                    0.1,
                    1 - ((temperature - 30) / 20) * 0.8
                )

            photosynthesis_rate = (
                min(
                    light_factor,
                    co2_factor,
                    temperature_factor
                ) * 100
            )

            st.metric(
                "Estimated Photosynthesis Rate",
                f"{photosynthesis_rate:.1f}%"
            )

            st.progress(
                int(photosynthesis_rate)
            )

            limiting_factors = {
                "Light": light_factor,
                "Carbon dioxide": co2_factor,
                "Temperature": temperature_factor
            }

            limiting_factor = min(
                limiting_factors,
                key=limiting_factors.get
            )

            st.write(
                f"**Main limiting factor:** {limiting_factor}"
            )

            if light_intensity == 0:
                st.warning(
                    "Without light, the light-dependent reactions "
                    "cannot proceed, so oxygen production from "
                    "photosynthesis stops."
                )

            elif photosynthesis_rate >= 80:
                st.success(
                    "Conditions are favorable in this simplified "
                    "model for a relatively high photosynthesis rate."
                )

            else:
                st.info(
                    "At least one environmental factor is limiting "
                    "the estimated photosynthesis rate."
                )

            st.caption(
                "Educational model only. This simplified simulation "
                "uses the lowest of three factor scores. It is not "
                "a measured biological rate or a full plant-growth model."
            )

            st.divider()

            st.markdown("**Explore External Learning Resources**")

            st.write("""
            Additional resources mentioned in the research:

            - Reading University Waterweed Photosynthesis Simulator.
            - BioMan Biology Photosynthesis Interactive.

            Suggested investigations:

            1. Compare the effect of different light intensities.
            2. Investigate how carbon dioxide availability changes
               photosynthesis.
            3. Explore why temperature can affect enzyme activity
               and photosynthesis.
            """)

            st.divider()

            # ==========================================
            # 6. KNOWLEDGE CHECK
            # ==========================================

            st.subheader("6. Knowledge Check")

            st.write("""
            Test your understanding of biological processes.
            """)

            q1 = st.radio(
                "1. How are photosynthesis and cellular "
                "respiration related?",
                [
                    "A) Both require sunlight and produce glucose.",
                    "B) Photosynthesis produces glucose and oxygen, "
                    "which are used in cellular respiration.",
                    "C) Cellular respiration only occurs in animals.",
                    "D) Both processes break down ATP to create CO2."
                ],
                key="process_q1"
            )

            q2 = st.radio(
                "2. Which statement correctly describes "
                "passive transport?",
                [
                    "A) It moves substances from low to high "
                    "concentration using ATP.",
                    "B) It moves substances from high to low "
                    "concentration without using ATP.",
                    "C) It always requires protein pumps and ATP."
                ],
                key="process_q2"
            )

            q3 = st.radio(
                "3. An aquatic plant is placed in a sealed "
                "chamber and the light is turned off. "
                "What happens to photosynthetic oxygen production?",
                [
                    "A) It increases because darkness activates "
                    "chlorophyll.",
                    "B) It continues at the same rate.",
                    "C) It stops because the light-dependent "
                    "reactions cannot proceed."
                ],
                key="process_q3"
            )

            if st.button(
                "Submit Answers",
                key="process_submit"
            ):

                score = 0

                if q1.startswith("B)"):
                    score += 1

                if q2.startswith("B)"):
                    score += 1

                if q3.startswith("C)"):
                    score += 1

                st.session_state.process_score = score

            if "process_score" in st.session_state:

                score = st.session_state.process_score

                st.metric(
                    "Your Score",
                    f"{score}/3"
                )

                if score == 3:
                    st.success(
                        "Excellent! You understand the main "
                        "biological processes."
                    )

                elif score == 2:
                    st.info(
                        "Good work! Review the concept you missed."
                    )

                else:
                    st.warning(
                        "Review the lesson and try again."
                    )

                with st.expander("View Answer Key"):

                    st.markdown("""
                    **Question 1: B.**

                    Photosynthesis produces glucose and oxygen,
                    which are reactants in cellular respiration.

                    **Question 2: B.**

                    Passive transport moves substances down
                    their concentration gradient, from high
                    to low concentration, without requiring ATP.

                    Active transport moves substances against
                    their concentration gradient and requires energy.

                    **Question 3: C.**

                    Oxygen production from photosynthesis stops
                    because the light-dependent reactions require
                    light energy.

                    Without light, chlorophyll cannot provide
                    the energy needed for these reactions.
                    """)

# OTHER MODULES

# ==========================================
# EXPERIMENT LAB
# ==========================================

elif st.session_state.page == "Experiment Lab":

    st.title("Experiment Lab")

    st.write("""
    Explore the scientific method and learn how to design,
    conduct, analyze, and evaluate scientific investigations.
    """)

    st.divider()

    # ==========================================
    # 1. SCIENTIFIC METHOD
    # ==========================================

    st.subheader("1. Introduction to the Scientific Method")

    st.write("""
    The scientific method is a systematic process used by
    scientists to investigate questions, test explanations,
    and develop conclusions based on evidence.

    It helps ensure that scientific investigations are
    organized, observable, and repeatable.
    """)

    scientific_steps = {
        "Step": [
            "1. Observation",
            "2. Question",
            "3. Research",
            "4. Hypothesis",
            "5. Experiment",
            "6. Data Analysis",
            "7. Conclusion"
        ],
        "Description": [
            "Identify something interesting or a pattern.",
            "Develop a specific question about the observation.",
            "Gather information about the topic.",
            "Propose a testable explanation or prediction.",
            "Design and conduct an investigation.",
            "Organize and interpret the collected data.",
            "Use evidence to explain the results."
        ]
    }

    st.table(scientific_steps)

    st.info(
        "Scientific investigations are not always strictly "
        "linear. Scientists may repeat steps or revise "
        "their questions as new evidence appears."
    )

    st.divider()

    # ==========================================
    # 2. FORMULATING HYPOTHESES
    # ==========================================

    st.subheader("2. Formulating Hypotheses")

    st.write("""
    A hypothesis is a testable proposed explanation or
    prediction about an observation.

    A useful way to write a hypothesis is the
    If-Then-Because format.
    """)

    st.markdown("**Hypothesis Structure**")

    st.code("""
    If [independent variable changes],
    then [dependent variable will change],
    because [scientific explanation].
    """)

    st.markdown("**Example**")

    st.write("""
    Research question:

    How does light intensity affect the rate of photosynthesis?

    Hypothesis:

    If light intensity increases, then the rate of
    photosynthesis will increase, because more light energy
    is available for the light-dependent reactions.
    """)

    st.markdown("**Practice: Write Your Own Hypothesis**")

    hypothesis_topic = st.selectbox(
        "Choose an investigation topic:",
        [
            "Light intensity and photosynthesis",
            "Temperature and dissolving speed",
            "Surface area and reaction speed",
            "Water availability and plant growth"
        ],
        key="experiment_hypothesis_topic"
    )

    student_hypothesis = st.text_area(
        "Write your hypothesis using If-Then-Because:",
        placeholder="If..., then..., because...",
        key="experiment_hypothesis_text"
    )

    if st.button(
        "Save Hypothesis",
        key="experiment_hypothesis_save"
    ):

        if len(student_hypothesis.strip()) >= 15:

            st.session_state.experiment_saved_hypothesis = (
                student_hypothesis
            )

            st.success(
                "Your hypothesis has been saved for this session."
            )

        else:
            st.warning(
                "Write a more complete hypothesis before saving."
            )

    st.divider()

    # ==========================================
    # 3. EXPERIMENTAL VARIABLES
    # ==========================================

    st.subheader("3. Experimental Variables")

    st.write("""
    Variables are factors that can change or be measured
    during an experiment.

    Scientists identify three important types of variables.
    """)

    variables = {
        "Variable": [
            "Independent Variable",
            "Dependent Variable",
            "Controlled Variables"
        ],
        "Meaning": [
            "The factor deliberately changed by the researcher.",
            "The factor measured or observed during the experiment.",
            "Factors kept constant to make the investigation fair."
        ],
        "Photosynthesis Example": [
            "Light intensity",
            "Rate of photosynthesis",
            "Plant type, water volume, and temperature"
        ]
    }

    st.table(variables)

    st.markdown("**Practice: Identify the Variables**")

    st.write("""
    A student investigates how different amounts of light
    affect the number of oxygen bubbles released by an
    aquatic plant each minute.

    The student changes the distance between a lamp
    and the plant while keeping the plant type and
    water temperature constant.
    """)

    variable_answer_1 = st.radio(
        "1. What is the independent variable?",
        [
            "Number of oxygen bubbles",
            "Distance between the lamp and plant",
            "Plant type"
        ],
        key="experiment_variable_1"
    )

    variable_answer_2 = st.radio(
        "2. What is the dependent variable?",
        [
            "Number of oxygen bubbles per minute",
            "Distance between the lamp and plant",
            "Water temperature"
        ],
        key="experiment_variable_2"
    )

    variable_answer_3 = st.radio(
        "3. Which is a controlled variable?",
        [
            "Number of oxygen bubbles",
            "Distance between the lamp and plant",
            "Water temperature"
        ],
        key="experiment_variable_3"
    )

    if st.button(
        "Check Variable Answers",
        key="experiment_variables_submit"
    ):

        variable_score = 0

        if variable_answer_1 == "Distance between the lamp and plant":
            variable_score += 1

        if variable_answer_2 == "Number of oxygen bubbles per minute":
            variable_score += 1

        if variable_answer_3 == "Water temperature":
            variable_score += 1

        st.session_state.experiment_variable_score = variable_score

    if "experiment_variable_score" in st.session_state:

        st.metric(
            "Variable Identification Score",
            f"{st.session_state.experiment_variable_score}/3"
        )

    st.divider()

    # ==========================================
    # 4. VIRTUAL EXPERIMENT
    # ==========================================

    st.subheader("4. Virtual Experiments")

    st.write("""
    Conduct a simplified virtual investigation to explore
    how light intensity affects the rate of photosynthesis.

    In this model, oxygen bubble production is used as
    an indicator of photosynthetic activity.
    """)

    st.markdown("**Experiment: Light and Photosynthesis**")

    st.write("""
    Adjust the lamp distance to investigate how the
    availability of light affects photosynthesis.
    """)

    lamp_distance = st.slider(
        "Distance between lamp and plant (cm)",
        min_value=5,
        max_value=100,
        value=20,
        key="experiment_lamp_distance"
    )

    # Simplified inverse-square relationship.
    # This is an educational approximation.

    relative_light = min(
        100,
        (20 / lamp_distance) ** 2 * 100
    )

    oxygen_bubbles = round(
        2 + (relative_light / 100) * 18,
        1
    )

    st.metric(
        "Estimated Relative Light Intensity",
        f"{relative_light:.1f}%"
    )

    st.metric(
        "Estimated Oxygen Bubbles",
        f"{oxygen_bubbles} per minute"
    )

    st.progress(
        int(relative_light)
    )

    st.caption(
        "This is a simplified mathematical simulation, "
        "not a real measurement. Actual photosynthesis "
        "depends on several environmental factors."
    )

    st.markdown("**Experiment Questions**")

    st.write("""
    1. What happens to light intensity when the lamp moves farther away?
    2. How does the estimated oxygen production change?
    3. Why might photosynthesis eventually stop increasing
       even if more light is available?
    """)

    st.divider()

    # ==========================================
    # 5. DATA COLLECTION AND ANALYSIS
    # ==========================================

    st.subheader("5. Data Collection and Analysis")

    st.write("""
    Scientists collect measurements during experiments
    and organize them into tables and graphs.

    This makes it easier to identify patterns and
    compare results.
    """)

    st.markdown("**Sample Experimental Data**")

    experiment_data = {
        "Lamp Distance (cm)": [10, 20, 30, 40, 50],
        "Oxygen Bubbles per Minute": [20, 18, 10, 6, 3]
    }

    st.table(experiment_data)

    st.markdown("**Analyze Your Own Data**")

    measured_distance = st.number_input(
        "Lamp distance (cm):",
        min_value=1,
        max_value=200,
        value=20,
        key="experiment_data_distance"
    )

    measured_bubbles = st.number_input(
        "Measured oxygen bubbles per minute:",
        min_value=0,
        max_value=1000,
        value=18,
        key="experiment_data_bubbles"
    )

    if st.button(
        "Record Measurement",
        key="experiment_record_data"
    ):

        if "experiment_measurements" not in st.session_state:
            st.session_state.experiment_measurements = []

        st.session_state.experiment_measurements.append({
            "Lamp Distance (cm)": measured_distance,
            "Oxygen Bubbles per Minute": measured_bubbles
        })

        st.success("Measurement recorded.")

    if "experiment_measurements" in st.session_state:

        st.markdown("**Your Recorded Measurements**")

        st.dataframe(
            st.session_state.experiment_measurements,
            use_container_width=True
        )

        if st.button(
            "Clear Recorded Measurements",
            key="experiment_clear_data"
        ):

            st.session_state.experiment_measurements = []
            st.rerun()

    st.divider()

    # ==========================================
    # 6. CONCLUSIONS AND SCIENTIFIC REPORTS
    # ==========================================

    st.subheader("6. Conclusions and Scientific Reports")

    st.write("""
    A scientific conclusion explains what the experimental
    results mean and whether the evidence supports the
    original hypothesis.

    A strong conclusion includes:

    - The original research question.
    - A summary of the results.
    - Evidence from collected data.
    - Whether the hypothesis was supported.
    - Possible sources of error.
    - Suggestions for further investigation.
    """)

    st.markdown("**Conclusion Practice**")

    conclusion_choice = st.radio(
        "A student predicts that increasing light intensity "
        "will increase photosynthesis. Their results show "
        "that oxygen bubble production increases as the "
        "lamp moves closer. What is the best conclusion?",
        [
            "A) The results support the hypothesis under "
            "the conditions tested.",
            "B) The experiment proves that light is the "
            "only factor affecting photosynthesis.",
            "C) The hypothesis must be correct in every situation.",
            "D) No conclusion can be made from measurements."
        ],
        key="experiment_conclusion"
    )

    if st.button(
        "Check Conclusion",
        key="experiment_conclusion_submit"
    ):

        if conclusion_choice.startswith("A)"):
            st.success(
                "Correct! The evidence supports the hypothesis "
                "under the conditions tested."
            )

        else:
            st.error(
                "Not quite. Scientific conclusions must be "
                "limited to what the collected evidence supports."
            )

    st.divider()

    # ==========================================
    # EXPERIMENT LAB SUMMARY
    # ==========================================

    st.subheader("Experiment Lab Complete")

    st.write("""
    You have explored the main stages of scientific
    investigation, from asking questions and writing
    hypotheses to collecting data and evaluating conclusions.

    These skills can be applied to experiments in physics,
    chemistry, biology, and other scientific fields.
    """)

    if st.button(
        "Back to Dashboard",
        key="experiment_back_dashboard"
    ):

        st.session_state.page = "Dashboard"
        st.session_state.selected_lesson = None
        st.rerun()


# ==========================================
# SCIENCE CHALLENGES
# ==========================================


# ==========================================
# SCIENCE CHALLENGES
# ==========================================

elif st.session_state.page == "Science Challenges":

    st.title("Science Challenges")

    st.write(
        "Test your scientific knowledge by completing "
        "challenges from each ScienceLab module."
    )

    # INITIALIZE CHALLENGE STATE
    if "challenge_category" not in st.session_state:
        st.session_state.challenge_category = None

    if "challenge_results" not in st.session_state:
        st.session_state.challenge_results = None

    # ==========================================
    # CHALLENGE QUESTIONS
    # ==========================================

    challenge_data = {

        "Physics Lab": {
            "lessons": [
                "Motion and Movement",
                "Force and Acceleration",
                "Energy and Its Transformations",
                "Basic Principles of Electricity"
            ],

            "questions": [
                {
                    "question": "A car travels 100 meters in 20 seconds. What is its average speed?",
                    "options": ["2 m/s", "5 m/s", "20 m/s", "100 m/s"],
                    "answer": "5 m/s",
                    "explanation": "Average speed = distance / time = 100 / 20 = 5 m/s."
                },
                {
                    "question": "According to Newton's Second Law, what happens when the net force on an object increases while its mass stays constant?",
                    "options": [
                        "Its acceleration increases",
                        "Its mass increases",
                        "Its velocity becomes zero",
                        "Its energy disappears"
                    ],
                    "answer": "Its acceleration increases",
                    "explanation": "Newton's Second Law states that F = m × a. With constant mass, greater net force produces greater acceleration."
                },
                {
                    "question": "Which situation demonstrates the transformation of potential energy into kinetic energy?",
                    "options": [
                        "A book resting on a table",
                        "A ball falling from a height",
                        "A switched-off light bulb",
                        "A stationary bicycle"
                    ],
                    "answer": "A ball falling from a height",
                    "explanation": "As the ball falls, gravitational potential energy is converted into kinetic energy."
                },
                {
                    "question": "What is required for electric current to flow continuously through a simple circuit?",
                    "options": [
                        "An open circuit",
                        "A complete closed circuit",
                        "A broken wire",
                        "A disconnected battery"
                    ],
                    "answer": "A complete closed circuit",
                    "explanation": "A closed circuit provides a continuous path for electric charges to flow."
                }
            ]
        },

        "Chemistry Lab": {
            "lessons": [
                "Atomic Structure",
                "Chemical Elements and the Periodic Table",
                "Molecules and Chemical Compounds",
                "Properties of Matter",
                "Introduction to Chemical Reactions"
            ],

            "questions": [
                {
                    "question": "Which subatomic particle has a negative electrical charge?",
                    "options": ["Proton", "Neutron", "Electron", "Nucleus"],
                    "answer": "Electron",
                    "explanation": "Electrons have a negative charge and are found outside the atomic nucleus."
                },
                {
                    "question": "What determines the atomic number of an element?",
                    "options": [
                        "Number of neutrons",
                        "Number of protons",
                        "Number of electron shells",
                        "Total number of particles"
                    ],
                    "answer": "Number of protons",
                    "explanation": "The atomic number is equal to the number of protons in an atom's nucleus."
                },
                {
                    "question": "What is the chemical formula for water?",
                    "options": ["CO2", "O2", "H2O", "NaCl"],
                    "answer": "H2O",
                    "explanation": "A water molecule contains two hydrogen atoms and one oxygen atom."
                },
                {
                    "question": "Which of these is a chemical property of matter?",
                    "options": [
                        "Color",
                        "Density",
                        "Flammability",
                        "Melting point"
                    ],
                    "answer": "Flammability",
                    "explanation": "Flammability describes a substance's ability to undergo a chemical reaction with oxygen."
                },
                {
                    "question": "What is usually produced during a chemical reaction?",
                    "options": [
                        "New substances",
                        "Only a change in shape",
                        "The disappearance of all atoms",
                        "A change in the number of protons"
                    ],
                    "answer": "New substances",
                    "explanation": "Chemical reactions rearrange atoms and form new substances. Atoms are conserved."
                }
            ]
        },

        "Biology Lab": {
            "lessons": [
                "Cell Structure and Organelles",
                "Human Body Systems",
                "Ecosystems and Biodiversity",
                "Basic Biological Processes"
            ],

            "questions": [
                {
                    "question": "Which organelle is responsible for producing most of the energy used by a cell?",
                    "options": [
                        "Nucleus",
                        "Mitochondrion",
                        "Cell membrane",
                        "Ribosome"
                    ],
                    "answer": "Mitochondrion",
                    "explanation": "Mitochondria produce most of the ATP used by cells through cellular respiration."
                },
                {
                    "question": "Which body system transports oxygen and nutrients throughout the body?",
                    "options": [
                        "Digestive system",
                        "Nervous system",
                        "Circulatory system",
                        "Skeletal system"
                    ],
                    "answer": "Circulatory system",
                    "explanation": "The circulatory system moves blood, carrying oxygen and nutrients to body tissues."
                },
                {
                    "question": "What is biodiversity?",
                    "options": [
                        "The variety of living organisms in an area",
                        "The number of rocks in an ecosystem",
                        "The amount of sunlight in a forest",
                        "The temperature of an environment"
                    ],
                    "answer": "The variety of living organisms in an area",
                    "explanation": "Biodiversity refers to the variety of life, including different species, genes, and ecosystems."
                },
                {
                    "question": "Which process allows plants to produce glucose using sunlight?",
                    "options": [
                        "Respiration",
                        "Photosynthesis",
                        "Digestion",
                        "Fermentation"
                    ],
                    "answer": "Photosynthesis",
                    "explanation": "Photosynthesis uses light energy, carbon dioxide, and water to produce glucose and oxygen."
                }
            ]
        },

        "Experiment Lab": {
            "lessons": [
                "Scientific Method",
                "Formulating Hypotheses",
                "Identifying Variables",
                "Virtual Experiments and Data Collection"
            ],

            "questions": [
                {
                    "question": "What is the first step when investigating a scientific question?",
                    "options": [
                        "Writing the conclusion",
                        "Making an observation",
                        "Ignoring the results",
                        "Changing all variables"
                    ],
                    "answer": "Making an observation",
                    "explanation": "Scientific investigations often begin with observations that lead to questions."
                },
                {
                    "question": "Which statement is an example of a scientific hypothesis?",
                    "options": [
                        "Plants are interesting",
                        "Plants need things",
                        "If a plant receives more light, then it may grow faster because light supports photosynthesis",
                        "I like studying plants"
                    ],
                    "answer": "If a plant receives more light, then it may grow faster because light supports photosynthesis",
                    "explanation": "A hypothesis is a testable prediction that can be investigated through an experiment."
                },
                {
                    "question": "A student changes the amount of sunlight a plant receives. What is the independent variable?",
                    "options": [
                        "Plant height",
                        "Amount of sunlight",
                        "Number of leaves",
                        "Plant color"
                    ],
                    "answer": "Amount of sunlight",
                    "explanation": "The independent variable is the factor deliberately changed by the researcher."
                },
                {
                    "question": "Why should scientists record measurements during an experiment?",
                    "options": [
                        "To make the experiment longer",
                        "To avoid analyzing results",
                        "To collect evidence and identify patterns",
                        "To change the hypothesis automatically"
                    ],
                    "answer": "To collect evidence and identify patterns",
                    "explanation": "Recorded data provides evidence that scientists can analyze to draw conclusions."
                }
            ]
        }
    }

    # ==========================================
    # MAIN CATEGORY SELECTION
    # ==========================================

    if st.session_state.challenge_category is None:

        st.subheader("Choose a Challenge Section")

        st.write(
            "Select a science module to access its challenges."
        )

        categories = list(challenge_data.keys())

        category_columns = st.columns(2)

        for index, category in enumerate(categories):

            with category_columns[index % 2]:

                st.markdown(
                    f"### {category}"
                )

                st.write(
                    f"{len(challenge_data[category]['lessons'])} lessons included"
                )

                st.caption(
                    ", ".join(challenge_data[category]["lessons"])
                )

                if st.button(
                    "Open Challenges",
                    key=f"challenge_open_{index}",
                    use_container_width=True
                ):

                    st.session_state.challenge_category = category
                    st.session_state.challenge_results = None
                    st.rerun()

    # ==========================================
    # SELECTED CHALLENGE SECTION
    # ==========================================

    else:

        category = st.session_state.challenge_category

        selected_data = challenge_data[category]

        st.subheader(category)

        st.write("Lessons covered in this challenge:")

        for lesson in selected_data["lessons"]:
            st.write(f"• {lesson}")

        st.divider()

        # ==========================================
        # CHALLENGE QUIZ
        # ==========================================

        if st.session_state.challenge_results is None:

            st.subheader("Knowledge Assessment")

            st.write(
                "Answer every question and submit your responses "
                "to receive your results."
            )

            with st.form(
                key=f"challenge_form_{category}"
            ):

                user_answers = []

                for index, question in enumerate(
                    selected_data["questions"]
                ):

                    st.markdown(
                        f"**Question {index + 1}**"
                    )

                    st.write(question["question"])

                    answer = st.radio(
                        "Select your answer:",
                        question["options"],
                        key=f"challenge_{category}_{index}",
                        index=None
                    )

                    user_answers.append(answer)

                    st.divider()

                submitted = st.form_submit_button(
                    "Submit Answers",
                    use_container_width=True
                )

                if submitted:

                    if None in user_answers:

                        st.warning(
                            "Please answer all questions before submitting."
                        )

                    else:

                        score = 0

                        for index, question in enumerate(
                            selected_data["questions"]
                        ):

                            if user_answers[index] == question["answer"]:
                                score += 1

                        st.session_state.challenge_results = {
                            "score": score,
                            "answers": user_answers
                        }

                        st.rerun()

        # ==========================================
        # RESULTS AND EXPLANATIONS
        # ==========================================

        else:

            results = st.session_state.challenge_results

            score = results["score"]

            total = len(selected_data["questions"])

            percentage = (score / total) * 100

            st.subheader("Challenge Results")

            st.metric(
                "Your Score",
                f"{score} / {total}"
            )

            st.progress(percentage / 100)

            st.write(
                f"Final Result: {percentage:.0f}%"
            )

            if percentage == 100:
                st.success("Excellent work! All answers are correct.")

            elif percentage >= 60:
                st.info("Good effort! Review the explanations below.")

            else:
                st.warning(
                    "Keep practicing. Review the explanations "
                    "and try the challenge again."
                )

            st.divider()

            st.subheader("Answer Review")

            for index, question in enumerate(
                selected_data["questions"]
            ):

                user_answer = results["answers"][index]

                st.markdown(
                    f"**Question {index + 1}: {question['question']}**"
                )

                if user_answer == question["answer"]:

                    st.success(
                        f"Correct answer: {question['answer']}"
                    )

                else:

                    st.error(
                        f"Your answer: {user_answer}"
                    )

                    st.write(
                        f"Correct answer: {question['answer']}"
                    )

                st.caption(
                    f"Explanation: {question['explanation']}"
                )

                st.divider()

            # RETAKE CHALLENGE

            if st.button(
                "Try Again",
                key="challenge_retry",
                use_container_width=True
            ):

                st.session_state.challenge_results = None
                st.rerun()

        # ==========================================
        # BACK TO CATEGORY SELECTION
        # ==========================================

        if st.button(
            "Back to Challenge Sections",
            key="challenge_back_sections"
        ):

            st.session_state.challenge_category = None
            st.session_state.challenge_results = None
            st.rerun()

    # ==========================================
    # BACK TO DASHBOARD
    # ==========================================

    st.divider()

    if st.button(
        "Back to Dashboard",
        key="challenge_back_dashboard"
    ):

        st.session_state.page = "Dashboard"
        st.session_state.selected_lesson = None
        st.session_state.challenge_category = None
        st.session_state.challenge_results = None
        st.rerun()

