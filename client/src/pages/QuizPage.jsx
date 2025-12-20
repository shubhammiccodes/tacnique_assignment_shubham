import { useEffect, useState } from 'react';
import axios from 'axios';
import { useParams } from 'react-router-dom';

export default function QuizPage() {
    const { id } = useParams();
    const [quiz, setQuiz] = useState(null);
    const [answers, setAnswers] = useState({});
    const [result, setResult] = useState(null);

    useEffect(() => {
        axios.get(`http://127.0.0.1:8000/api/quizzes/${id}`)
            .then(res => setQuiz(res.data))
            .catch(err => console.error(err));
    }, [id]);

    const handleSelect = (qIndex, option) => {
        setAnswers({ ...answers, [qIndex]: option });
    };

    const handleSubmit = async () => {
        try {
            const res = await axios.post(`http://127.0.0.1:8000/api/quizzes/${id}/solve`, {
                answers
            });
            setResult(res.data);
        } catch (err) {
            console.error(err);
            alert("Error submitting");
        }
    };

    if (!quiz) return <div className="p-10">Loading...</div>;

    if (result) return (
        <div className="flex flex-col items-center justify-center min-h-screen">
            <h1 className="text-4xl font-bold mb-4">Quiz Completed!</h1>
            <p className="text-2xl">Your Score: <span className="text-green-600">{result.score}</span> / {result.total}</p>
        </div>
    );

    return (
        <div className="max-w-2xl mx-auto p-6">
            <h1 className="text-3xl font-bold mb-6">{quiz.title}</h1>
            {quiz.questions.map((q, idx) => (
                <div key={idx} className="bg-white p-6 rounded shadow mb-6">
                    <h2 className="text-xl font-semibold mb-4">{q.title}</h2>
                    <div className="space-y-2">
                        {q.options.map((opt) => (
                            <label key={opt} className="flex items-center space-x-3 p-3 border rounded hover:bg-gray-50 cursor-pointer">
                                <input
                                    type="radio"
                                    name={`q-${idx}`}
                                    value={opt}
                                    onChange={() => handleSelect(idx, opt)}
                                />
                                <span>{opt}</span>
                            </label>
                        ))}
                    </div>
                </div>
            ))}
            <button onClick={handleSubmit} className="w-full bg-blue-600 text-white py-3 rounded font-bold text-lg">
                Submit Answers
            </button>
        </div>
    );
}