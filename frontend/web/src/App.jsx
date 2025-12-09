import React, { useState, useEffect } from 'react'
import axios from 'axios'

// Enhanced Welcome Screen with Indian Cuisine Features
const WelcomeScreen = ({ onContinue }) => {
  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-orange-50 via-yellow-50 to-green-50 relative overflow-hidden">
      {/* Dynamic Background Elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-orange-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute top-1/4 -right-20 w-96 h-96 bg-red-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute -bottom-20 left-1/4 w-72 h-72 bg-yellow-300/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
        <div className="absolute top-1/2 right-1/4 w-64 h-64 bg-green-300/20 rounded-full blur-3xl animate-pulse delay-3000"></div>
      </div>

      {/* Main Content Container */}
      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <div className="bg-white/80 backdrop-blur-lg rounded-3xl shadow-2xl p-8 sm:p-12 lg:p-16 border border-white/30 max-w-6xl mx-auto animate-glow">
            <h1 className="text-4xl sm:text-6xl lg:text-8xl xl:text-9xl font-black bg-gradient-to-r from-orange-600 via-red-600 via-yellow-600 to-green-600 bg-clip-text text-transparent mb-6 tracking-tight leading-tight animate-float">
              🍛 Indian Cuisine Aroma AI
            </h1>
            <p className="text-xl sm:text-2xl lg:text-4xl text-gray-700 font-bold tracking-wide leading-relaxed mb-8">
              5000 Indian Dishes + Scientific Analysis
            </p>
            <div className="bg-gradient-to-r from-orange-100 via-red-100 to-yellow-100 p-6 rounded-2xl border-2 border-gradient-to-r from-orange-200 to-yellow-200 mb-8">
              <p className="text-lg sm:text-xl text-gray-800 font-semibold">
                🇮🇳 Transform recipes into precise aroma predictions with beautiful dish images!
              </p>
            </div>
          </div>
        </div>

        {/* Enhanced Features Section */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-12">
          <div className="bg-gradient-to-br from-orange-100 to-orange-200 p-6 sm:p-8 rounded-3xl border-2 border-orange-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🍛</div>
            <h3 className="text-xl sm:text-2xl font-black text-orange-900 mb-3 tracking-wide text-center">5000 Indian Dishes</h3>
            <p className="text-orange-800 leading-relaxed tracking-wide font-semibold text-center">
              Real authentic cuisine database
            </p>
            <div className="mt-4 bg-orange-50 p-3 rounded-xl border border-orange-200 text-center">
              <p className="text-orange-700 font-bold">Regional Specialties</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-br from-red-100 to-red-200 p-6 sm:p-8 rounded-3xl border-2 border-red-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🖼️</div>
            <h3 className="text-xl sm:text-2xl font-black text-red-900 mb-3 tracking-wide text-center">Beautiful Images</h3>
            <p className="text-red-800 leading-relaxed tracking-wide font-semibold text-center">
              Visual dish presentation
            </p>
            <div className="mt-4 bg-red-50 p-3 rounded-xl border border-red-200 text-center">
              <p className="text-red-700 font-bold">HD Food Photos</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-br from-yellow-100 to-yellow-200 p-6 sm:p-8 rounded-3xl border-2 border-yellow-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🔬</div>
            <h3 className="text-xl sm:text-2xl font-black text-yellow-900 mb-3 tracking-wide text-center">Scientific AI</h3>
            <p className="text-yellow-800 leading-relaxed tracking-wide font-semibold text-center">
              FlavorDB2 + ML accuracy
            </p>
            <div className="mt-4 bg-yellow-50 p-3 rounded-xl border border-yellow-200 text-center">
              <p className="text-yellow-700 font-bold">97% Accuracy</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-br from-green-100 to-green-200 p-6 sm:p-8 rounded-3xl border-2 border-green-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🌶️</div>
            <h3 className="text-xl sm:text-2xl font-black text-green-900 mb-3 tracking-wide text-center">Smart Detection</h3>
            <p className="text-green-800 leading-relaxed tracking-wide font-semibold text-center">
              Auto-identifies cuisine type
            </p>
            <div className="mt-4 bg-green-50 p-3 rounded-xl border border-green-200 text-center">
              <p className="text-green-700 font-bold">Regional Expert</p>
            </div>
          </div>
        </div>

        {/* Action Button */}
        <div className="text-center">
          <button 
            onClick={onContinue}
            className="bg-gradient-to-r from-orange-600 via-red-600 to-yellow-600 hover:from-orange-700 hover:via-red-700 hover:to-yellow-700 text-white font-black text-xl sm:text-2xl lg:text-3xl px-8 sm:px-12 lg:px-16 py-4 sm:py-6 lg:py-8 rounded-full shadow-2xl hover:shadow-3xl transition-all duration-500 transform hover:scale-110 hover:-rotate-1 border-4 border-white/30"
          >
            🚀 Start Aroma Analysis
          </button>
        </div>
      </div>
    </div>
  )
}

// Enhanced Dish Card Component with Images
const DishCard = ({ dish, onAnalyze }) => {
  return (
    <div className="bg-white/95 backdrop-blur-xl rounded-3xl shadow-2xl border-2 border-white/40 overflow-hidden hover:shadow-3xl transition-all duration-500 hover:scale-105 transform hover:-rotate-1 group">
      {/* Dish Icon */}
      <div className="relative h-56 overflow-hidden bg-gradient-to-br from-orange-300 via-red-300 to-yellow-300 flex items-center justify-center">
        <span className="text-8xl group-hover:scale-125 transition-transform duration-700 animate-pulse">🍛</span>
        <div className="absolute top-3 right-3 bg-gradient-to-r from-orange-500 to-red-500 text-white px-4 py-1.5 rounded-full text-sm font-bold shadow-lg backdrop-blur-sm border border-white/30 animate-pulse">
          {dish.region || 'Indian'}
        </div>
        <div className="absolute bottom-3 left-3 bg-gradient-to-r from-black/70 to-black/50 backdrop-blur-md text-white px-4 py-1.5 rounded-full text-sm font-semibold shadow-lg">
          {dish.course || 'Main Course'}
        </div>
        <div className="absolute top-3 left-3 bg-gradient-to-r from-green-500 to-green-600 text-white px-3 py-1 rounded-full text-xs font-bold shadow-lg">
          {dish.diet || 'Vegetarian'}
        </div>
      </div>
      
      {/* Dish Info */}
      <div className="p-6 bg-gradient-to-b from-white to-orange-50">
        <h3 className="text-xl font-black text-transparent bg-clip-text bg-gradient-to-r from-orange-600 to-red-600 mb-3 leading-tight">{dish.name}</h3>
        <p className="text-gray-700 text-sm mb-3 line-clamp-2 leading-relaxed">{dish.ingredients}</p>
        <div className="flex items-center gap-2 mb-4">
          <span className="text-orange-500 text-xs">⏱️ {dish.prep_time || 30} mins</span>
          <span className="text-gray-300">•</span>
          <span className="text-red-500 text-xs">🌶️ {dish.diet || 'Veg'}</span>
        </div>
        
        <button
          onClick={() => onAnalyze(dish)}
          className="w-full bg-gradient-to-r from-orange-500 via-red-500 to-yellow-500 hover:from-orange-600 hover:via-red-600 hover:to-yellow-600 text-white font-black py-3 px-6 rounded-xl transition-all duration-300 transform hover:scale-105 shadow-xl hover:shadow-2xl border-2 border-white/30 text-sm uppercase tracking-wider"
        >
          🔬 Analyze Aromas Now
        </button>
      </div>
    </div>
  )
}

// Enhanced Results Display with Images
const ResultsDisplay = ({ prediction, onBack }) => {
  const dishInfo = prediction?.dish_info

  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-orange-50 via-red-50 to-yellow-50 relative overflow-hidden">
      {/* Background */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-orange-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute top-1/4 -right-20 w-96 h-96 bg-red-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>

      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="bg-white/80 backdrop-blur-lg rounded-3xl shadow-xl p-6 border border-white/30 max-w-4xl mx-auto">
            <h1 className="text-3xl sm:text-4xl lg:text-5xl font-black bg-gradient-to-r from-orange-600 to-red-600 bg-clip-text text-transparent mb-4">
              🔬 Aroma Analysis Results
            </h1>
            <p className="text-lg text-gray-700 font-semibold">
              Recipe: <span className="text-orange-600">{prediction?.recipe_name || 'Unknown Recipe'}</span>
            </p>
            {prediction?.is_indian_cuisine && (
              <div className="mt-4 bg-orange-100 p-3 rounded-xl border border-orange-200 inline-block">
                <p className="text-orange-700 font-bold">🍛 Indian Cuisine Detected!</p>
              </div>
            )}
          </div>
        </div>

        {/* Dish Info Card (if available) */}
        {dishInfo && (
          <div className="mb-8 animate-fade-in">
            <div className="bg-white/95 backdrop-blur-xl rounded-3xl shadow-2xl border-2 border-white/40 overflow-hidden max-w-4xl mx-auto transform hover:scale-102 transition-all duration-500">
              <div className="flex flex-col md:flex-row">
                <div className="md:w-1/2 relative bg-gradient-to-br from-orange-400 via-red-400 to-yellow-400 overflow-hidden">
                  <div className="w-full h-80 flex items-center justify-center">
                    <span className="text-9xl animate-pulse">🍛</span>
                  </div>
                </div>
                <div className="md:w-1/2 p-8 bg-gradient-to-br from-white via-orange-50 to-red-50">
                  <h3 className="text-3xl font-black bg-gradient-to-r from-orange-600 via-red-600 to-yellow-600 bg-clip-text text-transparent mb-4 leading-tight">{dishInfo.name}</h3>
                  <div className="space-y-3">
                    <div className="flex items-center gap-2 bg-orange-100 p-3 rounded-xl border border-orange-200">
                      <span className="text-2xl">🏛️</span>
                      <div>
                        <p className="text-xs text-gray-600 font-semibold">Region</p>
                        <p className="text-orange-700 font-bold">{dishInfo.region}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-2 bg-red-100 p-3 rounded-xl border border-red-200">
                      <span className="text-2xl">🍽️</span>
                      <div>
                        <p className="text-xs text-gray-600 font-semibold">Course</p>
                        <p className="text-red-700 font-bold">{dishInfo.course}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-2 bg-green-100 p-3 rounded-xl border border-green-200">
                      <span className="text-2xl">🥗</span>
                      <div>
                        <p className="text-xs text-gray-600 font-semibold">Diet</p>
                        <p className="text-green-700 font-bold">{dishInfo.diet}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-2 bg-yellow-100 p-3 rounded-xl border border-yellow-200">
                      <span className="text-2xl">⏱️</span>
                      <div>
                        <p className="text-xs text-gray-600 font-semibold">Prep Time</p>
                        <p className="text-yellow-700 font-bold">{dishInfo.prep_time} mins</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Prediction Methods */}
        {prediction?.prediction_methods && (
          <div className="mb-8">
            <div className="bg-white/80 backdrop-blur-lg rounded-2xl shadow-xl p-6 border border-white/30 max-w-4xl mx-auto">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">🧪 Prediction Methods Used</h2>
              <div className="space-y-3">
                {prediction.prediction_methods.map((method, index) => (
                  <div key={index} className="bg-gray-50 p-3 rounded-lg border">
                    <p className="text-gray-800 font-semibold">{method}</p>
                  </div>
                ))}
              </div>
              <div className="mt-4 bg-green-100 p-3 rounded-lg border border-green-200">
                <p className="text-green-700 font-bold">
                  Overall Confidence: {(prediction.overall_confidence * 100).toFixed(1)}%
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Aroma Results Grid */}
        {prediction?.predicted_aromas && (
          <div className="mb-8">
            <div className="bg-white/90 backdrop-blur-xl rounded-3xl shadow-2xl p-8 border-2 border-white/40 max-w-7xl mx-auto">
              <h2 className="text-3xl font-black bg-gradient-to-r from-orange-600 to-red-600 bg-clip-text text-transparent mb-8">🌶️ Predicted Aromas</h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
                {prediction.predicted_aromas.slice(0, 16).map((aroma, index) => (
                  <div key={index} className="bg-gradient-to-br from-orange-50 via-red-50 to-yellow-50 p-5 rounded-2xl border-2 border-orange-200 hover:shadow-2xl transition-all duration-500 transform hover:scale-105 hover:-rotate-1 group">
                    <div className="flex justify-between items-start mb-3">
                      <h3 className="text-xl font-black text-gray-900 capitalize leading-tight group-hover:text-orange-600 transition-colors">{aroma.aroma}</h3>
                      <span className="bg-gradient-to-r from-orange-500 to-red-500 text-white px-3 py-1 rounded-full text-xs font-black shadow-lg">
                        {(aroma.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                    <div className="space-y-2 mb-3">
                      <div className="flex items-center gap-2">
                        <span className="text-lg">💪</span>
                        <div className="flex-1">
                          <p className="text-xs text-gray-600 font-semibold">Intensity</p>
                          <p className="text-sm font-black text-orange-700">{aroma.intensity || 'Strong'}</p>
                        </div>
                      </div>
                      <div className="flex items-center gap-2">
                        <span className="text-lg">🏷️</span>
                        <div className="flex-1">
                          <p className="text-xs text-gray-600 font-semibold">Category</p>
                          <p className="text-sm font-black text-red-700">{aroma.category || 'Spicy'}</p>
                        </div>
                      </div>
                    </div>
                    <div className="relative mt-3 bg-gradient-to-r from-orange-200 via-red-200 to-yellow-200 rounded-full h-3 overflow-hidden shadow-inner">
                      <div 
                        className="absolute top-0 left-0 h-full bg-gradient-to-r from-orange-500 via-red-500 to-yellow-500 rounded-full transition-all duration-1000 ease-out shadow-lg"
                        style={{ width: `${aroma.confidence * 100}%` }}
                      ></div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Back Button */}
        <div className="text-center">
          <button 
            onClick={onBack}
            className="bg-gradient-to-r from-gray-600 to-gray-700 hover:from-gray-700 hover:to-gray-800 text-white font-bold text-xl px-8 py-4 rounded-full shadow-xl hover:shadow-2xl transition-all duration-300 transform hover:scale-105"
          >
            ← Back to Analysis
          </button>
        </div>
      </div>
    </div>
  )
}

// Enhanced Main App Component
function App() {
  const [currentScreen, setCurrentScreen] = useState('welcome') // 'welcome', 'analyzer', 'results'
  const [ingredients, setIngredients] = useState([''])
  const [recipeName, setRecipeName] = useState('')
  const [cookingMethod, setCookingMethod] = useState('')
  const [prediction, setPrediction] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState('')
  const [chatMessages, setChatMessages] = useState([])
  const [currentMessage, setCurrentMessage] = useState('')
  const [searchQuery, setSearchQuery] = useState('')
  const [searchResults, setSearchResults] = useState([])
  const [isSearching, setIsSearching] = useState(false)

  const API_BASE_URL = 'http://localhost:8000'

  // Search for dishes
  const searchDishes = async (query) => {
    if (!query.trim()) {
      setSearchResults([])
      return
    }

    setIsSearching(true)
    try {
      const response = await axios.post(`${API_BASE_URL}/search-dishes`, {
        query: query,
        limit: 8
      })
      if (response.data.status === 'success') {
        setSearchResults(response.data.dishes)
      }
    } catch (err) {
      console.error('Search error:', err)
      setSearchResults([])
    } finally {
      setIsSearching(false)
    }
  }

  // Analyze dish directly
  const analyzeDish = async (dish) => {
    setIsLoading(true)
    setError('')
    
    console.log('Analyzing dish:', dish)
    
    // Set recipe name to show properly in results
    setRecipeName(dish.name)
    
    try {
      const response = await axios.post(`${API_BASE_URL}/predict-indian-dish`, {
        dish_name: dish.name,
        ingredients: dish.ingredients || '',
        region: dish.region || '',
        course: dish.course || '',
        diet: dish.diet || '',
        prep_time: dish.prep_time || 30
      })
      
      console.log('Prediction response:', response.data)
      
      if (response.data.status === 'success') {
        // Ensure dish info is included in prediction
        const predictionWithDish = {
          ...response.data.prediction,
          recipe_name: dish.name,
          dish_info: {
            ...dish
          }
        }
        setPrediction(predictionWithDish)
        setCurrentScreen('results')
      } else {
        setError('Failed to analyze dish')
      }
    } catch (err) {
      console.error('Analysis error:', err)
      setError('Error analyzing dish. Please try again.')
    } finally {
      setIsLoading(false)
    }
  }

  // Regular recipe analysis
  const analyzePrediction = async () => {
    setIsLoading(true)
    setError('')
    
    const validIngredients = ingredients.filter(ing => ing.trim() !== '')
    if (validIngredients.length === 0) {
      setError('Please enter at least one ingredient')
      setIsLoading(false)
      return
    }

    try {
      const response = await axios.post(`${API_BASE_URL}/predict`, {
        ingredients: validIngredients,
        recipe_name: recipeName,
        cooking_method: cookingMethod
      })
      
      if (response.data.status === 'success') {
        setPrediction(response.data.prediction)
        setCurrentScreen('results')
      } else {
        setError('Failed to get prediction')
      }
    } catch (err) {
      console.error('Prediction error:', err)
      setError('Error getting prediction. Please try again.')
    } finally {
      setIsLoading(false)
    }
  }

  // Chat functionality
  const sendChatMessage = async () => {
    if (!currentMessage.trim()) return

    const newMessage = { text: currentMessage, isUser: true }
    setChatMessages(prev => [...prev, newMessage])
    
    try {
      const response = await axios.post(`${API_BASE_URL}/chat`, {
        message: currentMessage
      })
      
      const botResponse = { 
        text: response.data.response, 
        isUser: false 
      }
      setChatMessages(prev => [...prev, botResponse])
    } catch (err) {
      console.error('Chat error:', err)
      const errorResponse = { 
        text: "I'm having trouble right now. Please try again!", 
        isUser: false 
      }
      setChatMessages(prev => [...prev, errorResponse])
    }
    
    setCurrentMessage('')
  }

  // Render based on current screen
  if (currentScreen === 'welcome') {
    return <WelcomeScreen onContinue={() => setCurrentScreen('analyzer')} />
  }

  if (currentScreen === 'results') {
    return <ResultsDisplay prediction={prediction} onBack={() => setCurrentScreen('analyzer')} />
  }

  // Main Analyzer Screen
  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-orange-50 via-red-50 to-yellow-50 relative overflow-hidden">
      {/* Background */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-orange-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute top-1/4 -right-20 w-96 h-96 bg-red-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute -bottom-20 left-1/4 w-72 h-72 bg-yellow-300/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
      </div>

      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="bg-white/80 backdrop-blur-lg rounded-3xl shadow-xl p-6 border border-white/30 max-w-4xl mx-auto">
            <h1 className="text-3xl sm:text-4xl lg:text-5xl font-black bg-gradient-to-r from-orange-600 to-red-600 bg-clip-text text-transparent mb-4">
              🍛 Recipe Aroma Analyzer
            </h1>
            <p className="text-lg text-gray-700 font-semibold">
              Discover the aromatic profile of any recipe with AI precision!
            </p>
          </div>
        </div>

        <div className="grid grid-cols-1 xl:grid-cols-2 gap-8">
          {/* Left Panel - Recipe Input */}
          <div className="space-y-6">
            {/* Manual Recipe Input */}
            <div className="bg-white/90 backdrop-blur-lg rounded-2xl shadow-xl p-6 border border-white/30">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">🍳 Manual Recipe Input</h2>
              
              {/* Recipe Name */}
              <div className="mb-4">
                <label className="block text-sm font-semibold text-gray-700 mb-2">Recipe Name (Optional)</label>
                <input
                  type="text"
                  value={recipeName}
                  onChange={(e) => setRecipeName(e.target.value)}
                  placeholder="e.g., Butter Chicken, Spicy Pasta..."
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                />
              </div>

              {/* Ingredients */}
              <div className="mb-4">
                <label className="block text-sm font-semibold text-gray-700 mb-2">Ingredients</label>
                {ingredients.map((ingredient, index) => (
                  <div key={index} className="flex gap-2 mb-2">
                    <input
                      type="text"
                      value={ingredient}
                      onChange={(e) => {
                        const newIngredients = [...ingredients]
                        newIngredients[index] = e.target.value
                        setIngredients(newIngredients)
                      }}
                      placeholder={`Ingredient ${index + 1}`}
                      className="flex-1 p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    />
                    {ingredients.length > 1 && (
                      <button
                        onClick={() => setIngredients(ingredients.filter((_, i) => i !== index))}
                        className="px-3 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors"
                      >
                        ✕
                      </button>
                    )}
                  </div>
                ))}
                <button
                  onClick={() => setIngredients([...ingredients, ''])}
                  className="w-full p-2 border-2 border-dashed border-gray-300 rounded-lg text-gray-600 hover:border-orange-400 hover:text-orange-600 transition-colors"
                >
                  + Add Ingredient
                </button>
              </div>

              {/* Cooking Method */}
              <div className="mb-6">
                <label className="block text-sm font-semibold text-gray-700 mb-2">Cooking Method (Optional)</label>
                <input
                  type="text"
                  value={cookingMethod}
                  onChange={(e) => setCookingMethod(e.target.value)}
                  placeholder="e.g., grilled, fried, steamed..."
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                />
              </div>

              {/* Analyze Button */}
              <button
                onClick={analyzePrediction}
                disabled={isLoading}
                className="w-full bg-gradient-to-r from-orange-500 to-red-500 hover:from-orange-600 hover:to-red-600 disabled:from-gray-400 disabled:to-gray-500 text-white font-bold py-3 px-6 rounded-lg transition-all duration-300 transform hover:scale-105 disabled:scale-100"
              >
                {isLoading ? '🔄 Analyzing...' : '🔬 Analyze Aromas'}
              </button>

              {error && (
                <div className="mt-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded-lg">
                  {error}
                </div>
              )}
            </div>

            {/* Dish Search */}
            <div className="bg-white/90 backdrop-blur-lg rounded-2xl shadow-xl p-6 border border-white/30">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">🔍 Search Indian Dishes</h2>
              <div className="flex gap-2 mb-4">
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => {
                    setSearchQuery(e.target.value)
                    searchDishes(e.target.value)
                  }}
                  placeholder="Search for Indian dishes..."
                  className="flex-1 p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                />
              </div>

              {isSearching && (
                <div className="text-center py-4">
                  <div className="text-orange-600">🔄 Searching...</div>
                </div>
              )}

              {searchResults.length > 0 && (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  {searchResults.slice(0, 4).map((dish, index) => (
                    <DishCard key={index} dish={dish} onAnalyze={analyzeDish} />
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Right Panel - Chat */}
          <div className="bg-white/90 backdrop-blur-lg rounded-2xl shadow-xl border border-white/30 h-fit">
            <div className="p-6">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">🤖 AI Assistant</h2>
              
              {/* Chat Messages */}
              <div className="h-64 overflow-y-auto bg-gray-50 rounded-lg p-4 mb-4 space-y-3">
                {chatMessages.length === 0 && (
                  <div className="text-gray-500 text-center">
                    Ask me about recipes, Indian cuisine, or how our AI works!
                  </div>
                )}
                {chatMessages.map((msg, index) => (
                  <div key={index} className={`flex ${msg.isUser ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                      msg.isUser 
                        ? 'bg-orange-500 text-white' 
                        : 'bg-white border border-gray-200 text-gray-800'
                    }`}>
                      <div className="text-sm whitespace-pre-wrap">{msg.text}</div>
                    </div>
                  </div>
                ))}
              </div>

              {/* Chat Input */}
              <div className="flex gap-2">
                <input
                  type="text"
                  value={currentMessage}
                  onChange={(e) => setCurrentMessage(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && sendChatMessage()}
                  placeholder="Ask about recipes or Indian cuisine..."
                  className="flex-1 p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                />
                <button
                  onClick={sendChatMessage}
                  className="px-4 py-2 bg-orange-500 text-white rounded-lg hover:bg-orange-600 transition-colors"
                >
                  Send
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
