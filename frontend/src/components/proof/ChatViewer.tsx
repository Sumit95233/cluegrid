export function ChatViewer({ messages }: { messages: string[] }) {
  return <div>{messages.map((message, index) => <p key={index}>{message}</p>)}</div>;
}
