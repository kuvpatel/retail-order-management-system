import { useIsFetching } from "@tanstack/react-query";
import LoadingSpinner from "./LoadingSpinner";

export default function GlobalLoading() {
  const isFetching = useIsFetching();

  if (isFetching === 0) {
    return null;
  }

  return <LoadingSpinner />;
}