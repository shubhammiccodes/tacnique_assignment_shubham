import { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

export default function AdminPage() {
    const [title, setTitle] = useState('');
    const [questions, setQuestions] = useState([
        { title: '', options: ['', '', '', ''], correct_answer: '' }
    ]);
    const navigate = useNavigate();

    const handleQuestionChange = (index, field, value) => {
        const newQuestions = [...questions];
        newQuestions[index][field] = value;
        setQuestions(newQuestions);
    };

    const handleOptionChange = (qIndex, oIndex, value) => {
        const newQuestions = [...questions];
        newQuestions[qIndex].options[oIndex] = value;
        setQuestions(newQuestions);
    };

    const addQuestion = () => {
        setQuestions([...questions, { title: '', options: ['', '', '', ''], correct_answer: '' }]);
    };

    const handleSubmit = async () => {
        try {
            // Ensure backend URL is correct
            const res = await axios.post('http://127.0.0.1:8000/api/quizzes', {
                title,
                questions
            });
            alert(`Quiz Created! ID: ${res.data._id}`);
            // Optional: navigate or clear form
        } catch (error) {
            console.error(error);
            alert("Error creating quiz");
        }
    };

    return (
        <div className="max-w-3xl mx-auto p-6">
            <h1 className="text-3xl font-bold mb-6">Create a Quiz</h1>
            <input
                className="w-full p-2 border rounded mb-4"
                placeholder="Quiz Title"
                value={title} onChange={e => setTitle(e.target.value)}
            />

            {questions.map((q, qIndex) => (
                <div key={qIndex} className="bg-white p-4 rounded shadow mb-4">
                    <h3 className="font-bold mb-2">Question {qIndex + 1}</h3>
                    <input
                        className="w-full p-2 border rounded mb-2"
                        placeholder="Question Text"
                        value={q.title}
                        onChange={e => handleQuestionChange(qIndex, 'title', e.target.value)}
                    />
                    <div className="grid grid-cols-2 gap-2 mb-2">
                        {q.options.map((opt, oIndex) => (
                            <input
                                key={oIndex}
                                className="p-2 border rounded"
                                placeholder={`Option ${oIndex + 1}`}
                                value={opt}
                                onChange={e => handleOptionChange(qIndex, oIndex, e.target.value)}
                            />
                        ))}
                    </div>
                    <input
                        className="w-full p-2 border rounded bg-green-50"
                        placeholder="Copy paste correct answer here exactly"
                        value={q.correct_answer}
                        onChange={e => handleQuestionChange(qIndex, 'correct_answer', e.target.value)}
                    />
                </div>
            ))}

            <button onClick={addQuestion} className="bg-blue-500 text-white px-4 py-2 rounded mr-2">
                + Add Question
            </button>
            <button onClick={handleSubmit} className="bg-green-600 text-white px-6 py-2 rounded">
                Save Quiz
            </button>
        </div>
    );
}