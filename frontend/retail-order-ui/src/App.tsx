import AppRoutes from "./routes/AppRoutes";
import GlobalLoading from "./components/common/GlobalLoading";

function App() {
  return (
    <>
      <GlobalLoading />
      <AppRoutes />
    </>
  );
}

export default App;