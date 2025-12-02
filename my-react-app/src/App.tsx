import { useState, useEffect } from "react";

type Todo = {
  id: number;
  title: string;
  memo?: string;
  color: string;
  priority: number;
  deadline?: string;
  done: boolean;
};

function App() {
  const [title, setTitle] = useState("");
  const [memo, setMemo] = useState("");
  const [priority, setPriority] = useState(3); // ★初期値
  const [todos, setTodos] = useState<Todo[]>([]);

  const fetchTodos = async () => {
    const res = await fetch("http://localhost:8000/todos");
    const data = await res.json();
    setTodos(data);
  };

  const addTodo = async () => {
    await fetch("http://localhost:8000/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title,
        memo,
        priority, // ← ★ここに選択された数字が入る
      }),
    });

    fetchTodos();
  };

  useEffect(() => {
    fetchTodos();
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>TODO App</h2>

      <input
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        placeholder="タイトル"
      />

      <br />

      <textarea
        value={memo}
        onChange={(e) => setMemo(e.target.value)}
        placeholder="メモ"
      />

      <br />

      {/* ★ プルダウン（選択値 = 1〜4） */}
      <select value={priority} onChange={(e) => setPriority(Number(e.target.value))}>
        <option value={1}>優先度1（最重要）</option>
        <option value={2}>優先度2</option>
        <option value={3}>優先度3</option>
        <option value={4}>優先度4（低）</option>
      </select>

      <br />

      <button onClick={addTodo}>追加</button>

      <hr />

      <h3>一覧</h3>
      <ul>
        {todos.map((t) => (
          <li key={t.id}>
            {t.title}（優先度 {t.priority}）
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;