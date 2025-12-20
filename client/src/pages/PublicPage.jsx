import { useState, useEffect } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';

export default function PublicPage() {
    const [quizzes, setQuizzes] = useState([]);

    useEffect(() => {
        axios.get('http://127.0.0.1:8000/api/quizzes')
            .then(res => setQuizzes(res.data))
            .catch(err => console.error(err));
    }, []);

    return (
        <div className="max-w-4xl mx-auto p-6">
            <h1 className="text-4xl font-bold mb-8 text-center text-gray-800">Available Quizzes</h1>
            {quizzes.length === 0 ? (
                <p className="text-center text-gray-500">No quizzes available yet.</p>
            ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    {quizzes.map(quiz => (
                        <div key={quiz._id} className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow p-6 border border-gray-100">
                            <h2 className="text-2xl font-bold mb-2 text-gray-800">{quiz.title}</h2>
                            <p className="text-gray-600 mb-4">{quiz.questions ? quiz.questions.length : 0} Questions</p>
                            <Link
                                to={`/quiz/${quiz._id}`}
                                className="inline-block w-full text-center bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded transition-colors"
                            >
                                Start Quiz
                            </Link>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
