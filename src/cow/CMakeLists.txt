find_package(MPI REQUIRED)

add_executable(cow main.cpp)

target_compile_options(cow PRIVATE
	-Wall
	-Wextra
	-Wpedantic
	-Warray-bounds
)

target_link_libraries(cow PRIVATE MPI::MPI_CXX)
# target_link_libraries(bridge-ode-pde PUBLIC matplot)
