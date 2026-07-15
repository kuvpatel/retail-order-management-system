import { useLoading } from "../components/loading/LoadingProvider";

export function useMutationWithLoading() {
  const { startLoading, stopLoading } = useLoading();

  return {
    onMutate: () => startLoading(),
    onSettled: () => stopLoading(),
  };
}