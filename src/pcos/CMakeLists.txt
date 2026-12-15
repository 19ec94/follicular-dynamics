find_package(MPI REQUIRED)

add_executable(pcos main.cpp)

target_compile_options(pcos PRIVATE
	-Wall
	-Wextra
	-Wpedantic
	-Warray-bounds
)

target_link_libraries(pcos PRIVATE MPI::MPI_CXX)
# target_link_libraries(bridge-ode-pde PUBLIC matplot)
