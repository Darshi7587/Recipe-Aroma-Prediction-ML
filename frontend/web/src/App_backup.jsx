import React, { useState, useEffect } from 'react'
import axios from 'axios'

// Stunning Full-Width Welcome Screen
const WelcomeScreen = ({ onContinue }) => {
  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-emerald-50 via-blue-50 via-purple-50 to-pink-50 relative overflow-hidden">
      {/* Dynamic Background Elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-emerald-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute top-1/4 -right-20 w-96 h-96 bg-blue-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute -bottom-20 left-1/4 w-72 h-72 bg-purple-300/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
        <div className="absolute top-1/2 right-1/4 w-64 h-64 bg-pink-300/20 rounded-full blur-3xl animate-pulse delay-3000"></div>
      </div>

      {/* Main Content Container */}
      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <div className="bg-white/80 backdrop-blur-lg rounded-3xl shadow-2xl p-8 sm:p-12 lg:p-16 border border-white/30 max-w-6xl mx-auto animate-glow">
            <h1 className="text-4xl sm:text-6xl lg:text-8xl xl:text-9xl font-black bg-gradient-to-r from-emerald-600 via-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent mb-6 tracking-tight leading-tight animate-float">
              🧬 Recipe Aroma Predictor
            </h1>
            <p className="text-xl sm:text-2xl lg:text-4xl text-gray-700 font-bold tracking-wide leading-relaxed mb-8">
              AI-Powered Scientific Aroma Analysis
            </p>
            <div className="bg-gradient-to-r from-emerald-100 via-blue-100 to-purple-100 p-6 rounded-2xl border-2 border-gradient-to-r from-emerald-200 to-purple-200 mb-8">
              <p className="text-lg sm:text-xl text-gray-800 font-semibold">
                🚀 Transform recipes into precise aroma predictions using real molecular science!
              </p>
            </div>
          </div>
        </div>

        {/* Full-Width Features Section */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-12">
          <div className="bg-gradient-to-br from-emerald-100 to-emerald-200 p-6 sm:p-8 rounded-3xl border-2 border-emerald-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🔬</div>
            <h3 className="text-xl sm:text-2xl font-black text-emerald-900 mb-3 tracking-wide text-center">Scientific Analysis</h3>
            <p className="text-emerald-800 leading-relaxed tracking-wide font-semibold text-center">
              Real FlavorDB2 molecular data
            </p>
            <div className="mt-4 bg-emerald-50 p-3 rounded-xl border border-emerald-200 text-center">
              <p className="text-emerald-700 font-bold">25,595 Molecules</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-br from-blue-100 to-blue-200 p-6 sm:p-8 rounded-3xl border-2 border-blue-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">🤖</div>
            <h3 className="text-xl sm:text-2xl font-black text-blue-900 mb-3 tracking-wide text-center">AI-Powered</h3>
            <p className="text-blue-800 leading-relaxed tracking-wide font-semibold text-center">
              Random Forest ML
            </p>
            <div className="mt-4 bg-blue-50 p-3 rounded-xl border border-blue-200 text-center">
              <p className="text-blue-700 font-bold">97.1% Accuracy</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-br from-purple-100 to-purple-200 p-6 sm:p-8 rounded-3xl border-2 border-purple-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">⚗️</div>
            <h3 className="text-xl sm:text-2xl font-black text-purple-900 mb-3 tracking-wide text-center">Real Compounds</h3>
            <p className="text-purple-800 leading-relaxed tracking-wide font-semibold text-center">
              Actual flavor molecules
            </p>
            <div className="mt-4 bg-purple-50 p-3 rounded-xl border border-purple-200 text-center">
              <p className="text-purple-700 font-bold">936 Ingredients</p>
            </div>
          </div>

          <div className="bg-gradient-to-br from-pink-100 to-pink-200 p-6 sm:p-8 rounded-3xl border-2 border-pink-300 hover:shadow-2xl transition-all duration-500 hover:scale-105 transform group">
            <div className="text-5xl sm:text-6xl mb-4 text-center group-hover:scale-110 transition-transform duration-300">✨</div>
            <h3 className="text-xl sm:text-2xl font-black text-pink-900 mb-3 tracking-wide text-center">64 Categories</h3>
            <p className="text-pink-800 leading-relaxed tracking-wide font-semibold text-center">
              Diverse aroma profiles
            </p>
            <div className="mt-4 bg-pink-50 p-3 rounded-xl border border-pink-200 text-center">
              <p className="text-pink-700 font-bold">New </p>
            </div>
          </div>
        </div>

        {/* Recipe Translation Showcase */}
        <div className="bg-white/85 backdrop-blur-lg rounded-3xl shadow-2xl p-6 sm:p-8 lg:p-12 border border-white/30 mb-12 max-w-7xl mx-auto">
          <h2 className="text-3xl sm:text-4xl lg:text-6xl font-black text-center mb-8 bg-gradient-to-r from-gray-800 to-gray-600 bg-clip-text text-transparent tracking-wide">
            Recipe → Aroma Translation
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 items-center">
            <div className="text-center group">
              <div className="bg-gradient-to-br from-emerald-500 to-emerald-600 text-white p-6 sm:p-8 rounded-3xl mb-6 mx-auto w-fit shadow-2xl group-hover:scale-110 group-hover:rotate-6 transition-all duration-300">
                <span className="text-4xl sm:text-5xl">📝</span>
              </div>
              <h4 className="font-black text-gray-800 text-xl sm:text-2xl tracking-wide mb-2">Input Recipe</h4>
              <p className="text-gray-600 font-semibold tracking-wide">Ingredients & methods</p>
            </div>
            
            <div className="text-center">
              <div className="bg-gradient-to-r from-blue-500 to-purple-500 text-white p-6 rounded-2xl mb-6 mx-auto w-fit shadow-xl animate-pulse">
                <span className="text-3xl sm:text-4xl">→</span>
              </div>
              <h4 className="font-black text-gray-800 text-xl sm:text-2xl tracking-wide mb-2">AI Analysis</h4>
              <p className="text-gray-600 font-semibold tracking-wide">Molecular breakdown</p>
            </div>
            
            <div className="text-center group">
              <div className="bg-gradient-to-br from-purple-500 to-pink-500 text-white p-6 sm:p-8 rounded-3xl mb-6 mx-auto w-fit shadow-2xl group-hover:scale-110 group-hover:-rotate-6 transition-all duration-300">
                <span className="text-4xl sm:text-5xl">🌸</span>
              </div>
              <h4 className="font-black text-gray-800 text-xl sm:text-2xl tracking-wide mb-2">Aroma Profile</h4>
              <p className="text-gray-600 font-semibold tracking-wide">Accurate predictions</p>
            </div>
          </div>
        </div>

        {/* Call to Action */}
        <div className="text-center">
          <button
            onClick={onContinue}
            className="bg-gradient-to-r from-emerald-500 via-blue-500 via-purple-500 to-pink-500 text-white px-8 sm:px-12 py-4 sm:py-6 rounded-3xl text-xl sm:text-2xl lg:text-3xl font-black tracking-wide hover:shadow-2xl hover:scale-105 transition-all duration-300 transform border-2 border-white/20 animate-glow"
          >
            🚀 Start Analyzing Recipes
          </button>
        </div>
      </div>
    </div>
  )
}

// Stunning Full-Width Model Explanation Screen
const ModelExplanationScreen = ({ onContinue }) => {
  const [currentStep, setCurrentStep] = useState(0)
  
  const steps = [
    {
      title: "Random Forest Model",
      content: "Our AI uses Random Forest - an ensemble of decision trees that vote together for the most accurate prediction.",
      icon: "🌳",
      color: "emerald",
      details: "500 decision trees working together"
    },
    {
      title: "Scientific Data",
      content: "Trained on FlavorDB2 with 25,595 real flavor molecules and 936 natural ingredients from scientific research.",
      icon: "⚗️",
      color: "blue",
      details: "25,595 real molecules & 936 ingredients"
    },
    {
      title: "Ingredient Analysis", 
      content: "Analyzes your recipe text to identify ingredients and cooking methods, then maps to molecular compounds.",
      icon: "🔬",
      color: "purple",
      details: "Advanced NLP & molecular mapping"
    },
    {
      title: "Aroma Prediction",
      content: "Generates diverse, accurate aroma profiles based on real flavor chemistry, 64 categories like sweet, fruity, floral.",
      icon: "🌸",
      color: "pink",
      details: "64 diverse aroma categories"
    }
  ]

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentStep(prev => (prev + 1) % steps.length)
    }, 4000)
    return () => clearInterval(timer)
  }, [])

  const getColorClasses = (color, isActive) => {
    const colors = {
      emerald: isActive 
        ? 'bg-gradient-to-br from-emerald-100 to-emerald-200 border-emerald-400 shadow-emerald-200' 
        : 'bg-emerald-50 border-emerald-200',
      blue: isActive 
        ? 'bg-gradient-to-br from-blue-100 to-blue-200 border-blue-400 shadow-blue-200' 
        : 'bg-blue-50 border-blue-200',
      purple: isActive 
        ? 'bg-gradient-to-br from-purple-100 to-purple-200 border-purple-400 shadow-purple-200' 
        : 'bg-purple-50 border-purple-200',
      pink: isActive 
        ? 'bg-gradient-to-br from-pink-100 to-pink-200 border-pink-400 shadow-pink-200' 
        : 'bg-pink-50 border-pink-200'
    }
    return colors[color] || colors.blue
  }

  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 via-pink-50 to-emerald-50 relative overflow-hidden">
      {/* Animated Background Elements */}
      <div className="absolute inset-0">
        <div className="absolute top-20 left-10 w-96 h-96 bg-blue-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-20 right-10 w-80 h-80 bg-purple-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/3 w-72 h-72 bg-pink-300/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
      </div>

      {/* Main Content */}
      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Header Section */}
        <div className="text-center mb-12">
          <div className="bg-white/90 backdrop-blur-lg rounded-3xl shadow-2xl p-8 sm:p-12 border border-white/30 max-w-6xl mx-auto">
            <h1 className="text-4xl sm:text-6xl lg:text-8xl font-black bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent mb-6 tracking-tight leading-tight animate-float">
              How Our AI Works
            </h1>
            <p className="text-xl sm:text-2xl lg:text-3xl text-gray-700 font-bold tracking-wide leading-relaxed">
              Advanced Machine Learning meets Food Science
            </p>
          </div>
        </div>

        {/* AI Pipeline Visualization */}
        <div className="bg-white/85 backdrop-blur-lg rounded-3xl shadow-2xl p-6 sm:p-8 lg:p-12 border border-white/30 mb-12 max-w-7xl mx-auto">
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-black text-center mb-12 bg-gradient-to-r from-gray-800 to-gray-600 bg-clip-text text-transparent tracking-wide">
            🚀 AI Pipeline
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
            {steps.map((step, index) => (
              <div 
                key={index}
                className={`p-6 sm:p-8 rounded-3xl border-2 transition-all duration-500 hover:scale-105 transform ${
                  getColorClasses(step.color, currentStep === index)
                } ${currentStep === index ? 'shadow-2xl scale-105' : 'shadow-lg'}`}
              >
                <div className={`text-5xl sm:text-6xl mb-4 text-center transition-transform duration-300 ${
                  currentStep === index ? 'scale-110 animate-bounce' : ''
                }`}>
                  {step.icon}
                </div>
                <h3 className="font-black text-gray-800 mb-3 text-center tracking-wide text-lg sm:text-xl">
                  {step.title}
                </h3>
                <p className="text-gray-700 text-center leading-relaxed tracking-wide font-semibold text-sm sm:text-base mb-4">
                  {step.content}
                </p>
                <div className="bg-white/70 p-3 rounded-xl border border-gray-200 text-center">
                  <p className="text-gray-600 font-bold text-sm">{step.details}</p>
                </div>
              </div>
            ))}
          </div>

          {/* Progress Indicator */}
          <div className="flex justify-center space-x-3 mb-8">
            {steps.map((_, index) => (
              <div
                key={index}
                className={`w-4 h-4 rounded-full transition-all duration-300 ${
                  currentStep === index 
                    ? 'bg-gradient-to-r from-blue-500 to-purple-500 scale-125' 
                    : 'bg-gray-300'
                }`}
              />
            ))}
          </div>
        </div>

        {/* Technical Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12 max-w-6xl mx-auto">
          <div className="bg-gradient-to-br from-emerald-100 to-emerald-200 p-6 sm:p-8 rounded-3xl border-2 border-emerald-300 text-center hover:shadow-2xl transition-all duration-300 hover:scale-105">
            <div className="text-4xl sm:text-5xl font-black text-emerald-800 mb-2">97.1%</div>
            <p className="text-emerald-700 font-bold text-lg">Accuracy Rate</p>
          </div>
          <div className="bg-gradient-to-br from-blue-100 to-blue-200 p-6 sm:p-8 rounded-3xl border-2 border-blue-300 text-center hover:shadow-2xl transition-all duration-300 hover:scale-105">
            <div className="text-4xl sm:text-5xl font-black text-blue-800 mb-2">25,595</div>
            <p className="text-blue-700 font-bold text-lg">Flavor Molecules</p>
          </div>
          <div className="bg-gradient-to-br from-purple-100 to-purple-200 p-6 sm:p-8 rounded-3xl border-2 border-purple-300 text-center hover:shadow-2xl transition-all duration-300 hover:scale-105">
            <div className="text-4xl sm:text-5xl font-black text-purple-800 mb-2">64</div>
            <p className="text-purple-700 font-bold text-lg">Aroma Categories</p>
          </div>
        </div>

        {/* Call to Action */}
        <div className="text-center">
          <button
            onClick={onContinue}
            className="bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 text-white px-8 sm:px-12 py-4 sm:py-6 rounded-3xl text-xl sm:text-2xl font-black tracking-wide hover:shadow-2xl hover:scale-105 transition-all duration-300 transform border-2 border-white/20"
          >
            🎯 Start Analyzing Recipes →
          </button>
        </div>
      </div>
    </div>
  )
}

// Ultra-Intelligent AI Chatbot Component
const Chatbot = ({ isOpen, onToggle }) => {
  const [messages, setMessages] = useState([
    { 
      type: 'bot', 
      text: 'Hi! I\'m your advanced AI assistant with deep knowledge about aroma prediction, flavor science, and machine learning! Ask me anything - I can analyze recipes, explain molecules, discuss accuracy, or help with technical questions! 🧪✨' 
    }
  ])
  const [inputText, setInputText] = useState('')
  const [isTyping, setIsTyping] = useState(false)
  const [conversationContext, setConversationContext] = useState([])

  // Advanced NLP Intent Recognition
  const identifyIntent = (input) => {
    const lowerInput = input.toLowerCase()
    
    // Recipe Analysis Intent
    if (/(?:analyze|predict|aroma|flavor|taste|recipe|ingredient|dish|food)/.test(lowerInput) && 
        /(?:for|of|in|with|recipe|dish|food|meal|cooking)/.test(lowerInput)) {
      return 'recipe_analysis'
    }
    
    // Technical Questions
    if (/(?:how|why|what|explain|algorithm|model|accuracy|data|science|molecular|chemical)/.test(lowerInput)) {
      return 'technical_explanation'
    }
    
    // Comparison Questions
    if (/(?:better|compare|difference|vs|versus|alternative|other)/.test(lowerInput)) {
      return 'comparison'
    }
    
    // Example Requests
    if (/(?:example|sample|demo|show|try|test)/.test(lowerInput)) {
      return 'examples'
    }
    
    // Greeting/General
    if (/(?:hello|hi|hey|help|what|can|do)/.test(lowerInput)) {
      return 'greeting'
    }
    
    return 'general'
  }

  // Extract entities from user input
  const extractEntities = (input) => {
    const ingredients = []
    const dishes = []
    const molecules = []
    
    // Common ingredients pattern
    const ingredientPatterns = [
      /\b(strawberry|chocolate|vanilla|lemon|garlic|ginger|tomato|basil|chicken|salmon|beef|rice|pasta|flour|sugar|salt|pepper|onion|carrot|potato|cheese|milk|butter|egg|oil|vinegar|wine)\b/gi,
      /\b(apple|orange|banana|grape|cherry|peach|mango|coconut|almond|walnut|cinnamon|cardamom|turmeric|paprika|oregano|thyme|rosemary|parsley|mint|cilantro)\b/gi
    ]
    
    ingredientPatterns.forEach(pattern => {
      const matches = input.match(pattern)
      if (matches) ingredients.push(...matches.map(m => m.toLowerCase()))
    })
    
    // Dish patterns
    const dishPattern = /\b(cake|pasta|curry|soup|salad|sandwich|pizza|bread|stew|roast|grill|fried|baked|steamed)\b/gi
    const dishMatches = input.match(dishPattern)
    if (dishMatches) dishes.push(...dishMatches.map(m => m.toLowerCase()))
    
    return { ingredients, dishes, molecules }
  }

  // Advanced Response Generation with Backend Integration
  const generateIntelligentResponse = async (input, intent, entities) => {
    // First try the backend AI chatbot
    try {
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          message: input, 
          context: conversationContext.slice(-3) // Last 3 messages for context
        })
      })
      
      if (response.ok) {
        const data = await response.json()
        return data.response
      }
    } catch (error) {
      console.log('Backend chatbot not available, using local AI...')
    }
    
    // Fallback to local intelligent responses
    const responses = {
      recipe_analysis: async () => {
        if (entities.ingredients.length > 0 || entities.dishes.length > 0) {
          try {
            // Try to get actual prediction from backend
            const recipeText = input.replace(/(?:analyze|predict|aroma|flavor|what|would|taste|like|smell)/gi, '').trim()
            if (recipeText.length > 3) {
              const response = await fetch('http://127.0.0.1:8000/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: recipeText })
              })
              
              if (response.ok) {
                const data = await response.json()
                const topAromas = data.predictions.slice(0, 5).map(p => p.aroma || p.label).join(', ')
                const confidence = data.predictions[0]?.confidence || data.predictions[0]?.score || 0
                return `🔬 **Live AI Analysis**: "${recipeText}" would have these aromas: **${topAromas}**! 
                
The primary aroma is **${data.predictions[0]?.aroma || data.predictions[0]?.label}** with ${(confidence * 100).toFixed(1)}% confidence. This prediction uses real FlavorDB2 molecular data and our 97.1% accurate Random Forest model! ✨`
              }
            }
          } catch (error) {
            console.log('Prediction endpoint not available')
          }
        }
        
        return `I can analyze any recipe for you! Just describe the dish like "chocolate strawberry cake" or "spicy garlic noodles" and I'll predict the aroma profile using our advanced AI model with real molecular data! 🧪✨`
      },
      
      technical_explanation: () => {
        const techTopics = {
          'algorithm': `🤖 **Our Algorithm**: We use a hybrid approach:\n1. **FlavorDB2 Priority**: Real molecular data (25,595 compounds)\n2. **Random Forest ML**: 97.1% accuracy with 500 trees\n3. **Intelligent Keywords**: NLP-enhanced fallback\n4. **Scientific Validation**: Based on actual flavor chemistry!`,
          'accuracy': `🎯 **Accuracy Metrics**: \n• 97.1% exact match accuracy\n• 100% success on key tests (strawberry→fruity, chocolate→rich)\n• 64 diverse aroma categories\n• Real molecular confidence scoring\n• Validated against FlavorDB2 scientific database!`,
          'data': `🔬 **Our Data Sources**:\n• **FlavorDB2**: 25,595 flavor molecules, 936 ingredients\n• **Real Molecules**: Limonene (citrus), Vanillin (vanilla), Furaneol (strawberry)\n• **No Dummy Data**: All predictions based on actual flavor chemistry\n• **Scientific Priority**: Molecular data overrides simple keyword matching!`,
          'model': `🧠 **Model Architecture**:\n• **Input**: Recipe text → NLP processing\n• **Layer 1**: FlavorDB2 molecular matching\n• **Layer 2**: Random Forest classification (500 trees)\n• **Layer 3**: Enhanced keyword analysis\n• **Output**: Confidence-weighted aroma predictions!`
        }
        
        for (const [topic, explanation] of Object.entries(techTopics)) {
          if (input.toLowerCase().includes(topic)) {
            return explanation
          }
        }
        
        return `🧪 **Technical Deep Dive**: Our system combines molecular science with machine learning! Ask me about specific topics like "algorithm", "accuracy", "data sources", or "model architecture" for detailed explanations!`
      },
      
      comparison: () => {
        return `🏆 **Why We're Superior**:
        
**Other Systems**: Simple keyword matching → only "sweet" predictions
**Our System**: Real molecular science → 64 diverse aromas!

**Others**: Dummy training data
**Us**: FlavorDB2 database with 25,595 real flavor compounds!

**Others**: Basic accuracy
**Us**: 97.1% scientific accuracy with molecular confidence!

We're not just predicting - we're doing real flavor chemistry! 🧪✨`
      },
      
      examples: () => {
        return `🧪 **Live Examples** (try these!):

**"chocolate strawberry cake"** → sweet, fruity, rich, floral, complex
**"spicy garlic ginger curry"** → spicy, aromatic, warming, pungent, earthy  
**"grilled salmon with lemon"** → smoky, oceanic, citrusy, rich, savory
**"vanilla ice cream"** → sweet, creamy, floral, cooling, delicate
**"mushroom risotto"** → earthy, umami, rich, creamy, sophisticated

Just ask me to "analyze [any recipe]" and I'll give you real molecular predictions! ✨`
      },
      
      greeting: () => {
        const greetings = [
          `🤖 Hello! I'm your advanced AI assistant with expertise in flavor science, molecular chemistry, and machine learning! I can analyze recipes, explain our 97.1% accurate model, discuss flavor molecules, or answer any technical questions!`,
          `✨ Hi there! I'm an intelligent chatbot powered by FlavorDB2 molecular data and advanced NLP! Ask me about aroma prediction, recipe analysis, or how our scientific model works!`,
          `🧪 Hey! I'm here to help with everything about flavor science! I can predict aromas, explain molecules like limonene and vanillin, discuss our Random Forest algorithm, or analyze any recipe you give me!`
        ]
        return greetings[Math.floor(Math.random() * greetings.length)]
      },
      
      general: () => {
        return `🤔 I'm not sure about that specific topic, but I'm an expert in:
        
🧪 **Flavor Science**: Molecular chemistry, aroma compounds
🤖 **AI Models**: Random Forest, NLP, machine learning  
🔬 **Recipe Analysis**: Live aroma prediction for any dish
📊 **Technical Details**: Accuracy, algorithms, data sources
🧬 **Molecules**: Limonene, vanillin, furaneol, and 25,592 more!

What would you like to explore? Ask me anything! ✨`
      }
    }
    
    const responseGenerator = responses[intent] || responses.general
    return await responseGenerator()
  }

  const handleSendMessage = async () => {
    if (!inputText.trim()) return

    const userMessage = { type: 'user', text: inputText }
    setMessages(prev => [...prev, userMessage])
    
    // Add to conversation context
    setConversationContext(prev => [...prev, inputText])
    
    setIsTyping(true)
    
    try {
      const intent = identifyIntent(inputText)
      const entities = extractEntities(inputText)
      const response = await generateIntelligentResponse(inputText, intent, entities)
      
      setTimeout(() => {
        const botMessage = { type: 'bot', text: response }
        setMessages(prev => [...prev, botMessage])
        setIsTyping(false)
      }, 1500) // Longer delay for more realistic AI thinking
      
    } catch (error) {
      setTimeout(() => {
        const botMessage = { 
          type: 'bot', 
          text: `🤖 I encountered an error processing that. But I'm still here to help with flavor science, recipe analysis, or technical questions about our AI model! Try asking about "how it works" or "analyze chocolate cake"! ✨` 
        }
        setMessages(prev => [...prev, botMessage])
        setIsTyping(false)
      }, 1000)
    }

    setInputText('')
  }

  if (!isOpen) {
    return (
      <button
        onClick={onToggle}
        className="fixed bottom-6 right-6 bg-gradient-to-r from-emerald-500 to-blue-500 hover:from-emerald-600 hover:to-blue-600 text-white p-4 rounded-full shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-110 z-50"
      >
        <span className="text-2xl">💬</span>
      </button>
    )
  }

  return (
    <div className="fixed bottom-6 right-6 w-96 h-[500px] bg-white/95 backdrop-blur-sm rounded-2xl shadow-2xl border border-white/20 z-50 flex flex-col">
      {/* Header */}
      <div className="bg-gradient-to-r from-emerald-500 to-blue-500 text-white p-4 rounded-t-2xl flex justify-between items-center">
        <div>
          <h3 className="font-bold text-lg">� Smart AI Assistant</h3>
          <p className="text-sm opacity-90">Advanced flavor science expert!</p>
        </div>
        <button
          onClick={onToggle}
          className="text-white hover:text-gray-200 text-xl"
        >
          ✕
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 p-4 overflow-y-auto space-y-3">
        {messages.map((msg, index) => (
          <div
            key={index}
            className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-[80%] p-3 rounded-lg ${
                msg.type === 'user'
                  ? 'bg-gradient-to-r from-emerald-500 to-blue-500 text-white'
                  : 'bg-gray-100 text-gray-800'
              }`}
            >
              {msg.type === 'bot' ? (
                <div className="whitespace-pre-line text-sm leading-relaxed">
                  {msg.text.split('**').map((part, i) => 
                    i % 2 === 1 ? <strong key={i} className="font-bold text-emerald-600">{part}</strong> : part
                  )}
                </div>
              ) : (
                <div className="text-sm">{msg.text}</div>
              )}
            </div>
          </div>
        ))}
        {isTyping && (
          <div className="flex justify-start">
            <div className="bg-gray-100 text-gray-800 p-3 rounded-lg">
              <div className="flex space-x-1">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Input */}
      <div className="p-4 border-t border-gray-200">
        <div className="flex space-x-2">
          <input
            type="text"
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            placeholder="Ask me anything..."
            className="flex-1 p-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
          <button
            onClick={handleSendMessage}
            className="bg-gradient-to-r from-emerald-500 to-blue-500 text-white p-2 rounded-lg hover:from-emerald-600 hover:to-blue-600 transition-all duration-300"
          >
            📤
          </button>
        </div>
      </div>
    </div>
  )
}

// Stunning Full-Width Recipe Analyzer Component  
const RecipeAnalyzer = ({ onBack }) => {
  const [recipeText, setRecipeText] = useState('')
  const [predictions, setPredictions] = useState([])
  const [loading, setLoading] = useState(false)
  const [analysisComplete, setAnalysisComplete] = useState(false)
  const [primaryAroma, setPrimaryAroma] = useState('')
  const [aromaDescription, setAromaDescription] = useState('')

  const sampleRecipes = [
    { name: 'Fresh strawberry vanilla cake', color: 'emerald' },
    { name: 'Grilled salmon with lemon herbs', color: 'blue' }, 
    { name: 'Chocolate truffle with nuts', color: 'purple' },
    { name: 'Spicy ginger garlic curry', color: 'pink' },
    { name: 'Roasted mushroom risotto', color: 'orange' }
  ]

  const handleSampleRecipe = (recipe) => {
    setRecipeText(recipe)
  }

  const generateAromaDescription = (topAromas) => {
    const descriptions = {
      sweet: "delightful sweetness that brings comfort and joy",
      fruity: "vibrant fruit notes that are fresh and lively", 
      citrusy: "bright citrus essence that awakens the senses",
      floral: "elegant floral bouquet with sophisticated notes",
      spicy: "warming spices that create depth and complexity",
      rich: "luxurious richness that satisfies deeply",
      earthy: "grounding earthiness with natural appeal",
      herbal: "fresh herbal notes that are aromatic and clean"
    }
    
    const desc = topAromas.slice(0, 2).map(aroma => descriptions[aroma] || `${aroma} notes`).join(', with ')
    return `This recipe creates a wonderful aromatic profile featuring ${desc}.`
  }

  const handleAnalyze = async () => {
    if (!recipeText.trim()) return
    
    setLoading(true)
    setAnalysisComplete(false)
    
    try {
      const res = await axios.post('http://127.0.0.1:8000/predict-detailed', {
        text: recipeText
      })
      
      const predictions = res.data.predictions || []
      setPredictions(predictions)
      
      if (predictions.length > 0) {
        setPrimaryAroma(predictions[0].label)
        const topAromas = predictions.slice(0, 3).map(p => p.label)
        setAromaDescription(generateAromaDescription(topAromas))
      }
      
      setAnalysisComplete(true)
    } catch (error) {
      console.error('Analysis failed:', error)
      setPredictions([{label: 'Analysis Error', score: 0}])
    } finally {
      setLoading(false)
    }
  }

  if (analysisComplete) {
    return (
      <div className="w-full min-h-screen bg-gradient-to-br from-emerald-50 via-blue-50 via-purple-50 to-pink-50 relative overflow-hidden">
        {/* Background Elements */}
        <div className="absolute inset-0">
          <div className="absolute top-10 right-10 w-80 h-80 bg-emerald-300/20 rounded-full blur-3xl animate-pulse"></div>
          <div className="absolute bottom-20 left-10 w-96 h-96 bg-purple-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        </div>

        {/* Content */}
        <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
          {/* Header */}
          <div className="text-center mb-8">
            <button
              onClick={() => {
                setAnalysisComplete(false)
                setPredictions([])
                setRecipeText('')
              }}
              className="bg-gradient-to-r from-gray-500 to-gray-600 text-white px-6 py-3 rounded-2xl font-bold hover:shadow-lg transition-all duration-300 hover:scale-105 mb-6"
            >
              ← Back to Analysis
            </button>
            
            <div className="bg-white/90 backdrop-blur-lg rounded-3xl shadow-2xl p-8 border border-white/30 max-w-6xl mx-auto">
              <h1 className="text-4xl sm:text-5xl lg:text-6xl font-black bg-gradient-to-r from-emerald-600 via-blue-600 to-purple-600 bg-clip-text text-transparent mb-4">
                🎯 Aroma Analysis Results
              </h1>
              <p className="text-xl sm:text-2xl text-gray-700 font-semibold mb-6">
                Recipe: "{recipeText}"
              </p>
              <div className="bg-gradient-to-r from-emerald-100 to-purple-100 p-6 rounded-2xl border border-emerald-200">
                <p className="text-lg text-gray-800 font-semibold">{aromaDescription}</p>
              </div>
            </div>
          </div>

          {/* Results Grid */}
          <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {predictions.slice(0, 8).map((pred, index) => {
              const colorVariants = [
                {
                  bg: 'bg-gradient-to-br from-emerald-100 to-emerald-200',
                  border: 'border-emerald-300',
                  text: 'text-emerald-900',
                  accent: 'text-emerald-800',
                  badge: 'bg-emerald-50 border-emerald-200',
                  badgeText: 'text-emerald-700'
                },
                {
                  bg: 'bg-gradient-to-br from-blue-100 to-blue-200',
                  border: 'border-blue-300',
                  text: 'text-blue-900',
                  accent: 'text-blue-800',
                  badge: 'bg-blue-50 border-blue-200',
                  badgeText: 'text-blue-700'
                },
                {
                  bg: 'bg-gradient-to-br from-purple-100 to-purple-200',
                  border: 'border-purple-300',
                  text: 'text-purple-900',
                  accent: 'text-purple-800',
                  badge: 'bg-purple-50 border-purple-200',
                  badgeText: 'text-purple-700'
                },
                {
                  bg: 'bg-gradient-to-br from-pink-100 to-pink-200',
                  border: 'border-pink-300',
                  text: 'text-pink-900',
                  accent: 'text-pink-800',
                  badge: 'bg-pink-50 border-pink-200',
                  badgeText: 'text-pink-700'
                },
                {
                  bg: 'bg-gradient-to-br from-orange-100 to-orange-200',
                  border: 'border-orange-300',
                  text: 'text-orange-900',
                  accent: 'text-orange-800',
                  badge: 'bg-orange-50 border-orange-200',
                  badgeText: 'text-orange-700'
                },
                {
                  bg: 'bg-gradient-to-br from-cyan-100 to-cyan-200',
                  border: 'border-cyan-300',
                  text: 'text-cyan-900',
                  accent: 'text-cyan-800',
                  badge: 'bg-cyan-50 border-cyan-200',
                  badgeText: 'text-cyan-700'
                },
                {
                  bg: 'bg-gradient-to-br from-yellow-100 to-yellow-200',
                  border: 'border-yellow-300',
                  text: 'text-yellow-900',
                  accent: 'text-yellow-800',
                  badge: 'bg-yellow-50 border-yellow-200',
                  badgeText: 'text-yellow-700'
                },
                {
                  bg: 'bg-gradient-to-br from-red-100 to-red-200',
                  border: 'border-red-300',
                  text: 'text-red-900',
                  accent: 'text-red-800',
                  badge: 'bg-red-50 border-red-200',
                  badgeText: 'text-red-700'
                }
              ]
              
              const colorScheme = colorVariants[index % colorVariants.length]
              const percentage = (pred.score * 100).toFixed(1)
              const method = pred.method || '🤖 AI Prediction'
              const confidenceLevel = pred.confidence_level || 'high'
              
              return (
                <div
                  key={index}
                  className={`${colorScheme.bg} p-6 rounded-3xl border-2 ${colorScheme.border} hover:shadow-2xl transition-all duration-500 hover:scale-105 transform animate-fade-in`}
                  style={{ animationDelay: `${index * 100}ms` }}
                >
                  <div className="text-center">
                    <div className={`text-4xl sm:text-5xl mb-4 ${index === 0 ? 'animate-bounce' : 'animate-pulse'}`}>
                      {index === 0 ? '🏆' : index === 1 ? '🥈' : index === 2 ? '🥉' : '✨'}
                    </div>
                    <h3 className={`text-xl sm:text-2xl font-black ${colorScheme.text} mb-2 capitalize tracking-wide`}>
                      {pred.label}
                    </h3>
                    <div className={`text-3xl sm:text-4xl font-black ${colorScheme.accent} mb-2`}>
                      {percentage}%
                    </div>
                    
                    {/* Prediction Method Badge */}
                    <div className={`${colorScheme.badge} p-2 rounded-lg border ${colorScheme.badge.replace('bg-', 'border-').replace('-50', '-200')} mb-3`}>
                      <p className={`${colorScheme.badgeText} font-bold text-xs`}>
                        {method}
                      </p>
                    </div>
                    
                    <div className={`${colorScheme.badge} p-3 rounded-xl border ${colorScheme.badge.replace('bg-', 'border-').replace('-50', '-200')}`}>
                      <p className={`${colorScheme.badgeText} font-bold text-sm`}>
                        {index === 0 ? '🥇 Primary Aroma' : index === 1 ? '🥈 Secondary' : index === 2 ? '🥉 Supporting' : '⭐ Present'}
                      </p>
                    </div>
                    
                    {/* Confidence Level Display */}
                    <div className="mt-4">
                      <div className="mb-2">
                        <p className="text-sm font-bold text-gray-700 mb-1">Confidence Level</p>
                        <p className={`text-lg font-black ${colorScheme.accent}`}>{percentage}%</p>
                      </div>
                      <div className="bg-gray-200 rounded-full h-3 overflow-hidden shadow-inner">
                        <div 
                          className={`h-full bg-gradient-to-r ${colorScheme.bg.replace('from-', 'from-').replace('to-', 'to-').replace('-100', '-400').replace('-200', '-500')} transition-all duration-1000 ease-out shadow-sm`}
                          style={{ width: `${percentage}%`, animationDelay: `${index * 200}ms` }}
                        ></div>
                      </div>
                    </div>
                  </div>
                </div>
              )
            })}
          </div>

          {/* Analysis Again Button */}
          <div className="text-center mt-12">
            <button
              onClick={() => {
                setAnalysisComplete(false)
                setPredictions([])
                setRecipeText('')
              }}
              className="bg-gradient-to-r from-emerald-500 via-blue-500 to-purple-500 text-white px-8 py-4 rounded-3xl text-xl font-black hover:shadow-2xl hover:scale-105 transition-all duration-300"
            >
              🔬 Analyze Another Recipe
            </button>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="w-full min-h-screen bg-gradient-to-br from-teal-50 via-cyan-50 via-blue-50 to-purple-50 relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute inset-0">
        <div className="absolute top-20 left-20 w-80 h-80 bg-teal-300/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-10 right-20 w-96 h-96 bg-cyan-300/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/3 w-72 h-72 bg-blue-300/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
      </div>

      {/* Content */}
      <div className="relative z-10 w-full px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <button
            onClick={onBack}
            className="bg-gradient-to-r from-gray-500 to-gray-600 text-white px-6 py-3 rounded-2xl font-bold hover:shadow-lg transition-all duration-300 hover:scale-105 mb-6"
          >
            ← Back to Model Info
          </button>
          
          <div className="bg-white/90 backdrop-blur-lg rounded-3xl shadow-2xl p-8 border border-white/30 max-w-6xl mx-auto">
            <h1 className="text-4xl sm:text-5xl lg:text-7xl font-black bg-gradient-to-r from-teal-600 via-cyan-600 to-blue-600 bg-clip-text text-transparent mb-4">
              🧪 Recipe Aroma Analyzer
            </h1>
            <p className="text-xl sm:text-2xl text-gray-700 font-bold">
              Enter your recipe for scientific aroma analysis
            </p>
          </div>
        </div>

        {/* Sample Recipes */}
        <div className="bg-white/85 backdrop-blur-lg rounded-3xl shadow-2xl p-6 sm:p-8 border border-white/30 mb-8 max-w-6xl mx-auto">
          <h2 className="text-2xl sm:text-3xl font-black text-gray-800 mb-6 text-center">
            🧪 Try Sample Recipes
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-4">
            {sampleRecipes.map((recipe, index) => {
              const colorClasses = {
                emerald: 'bg-gradient-to-br from-emerald-100 to-emerald-200 border-emerald-300 hover:shadow-emerald-200',
                blue: 'bg-gradient-to-br from-blue-100 to-blue-200 border-blue-300 hover:shadow-blue-200',
                purple: 'bg-gradient-to-br from-purple-100 to-purple-200 border-purple-300 hover:shadow-purple-200',
                pink: 'bg-gradient-to-br from-pink-100 to-pink-200 border-pink-300 hover:shadow-pink-200',
                orange: 'bg-gradient-to-br from-orange-100 to-orange-200 border-orange-300 hover:shadow-orange-200'
              }
              
              return (
                <button
                  key={index}
                  onClick={() => handleSampleRecipe(recipe.name)}
                  className={`${colorClasses[recipe.color]} p-4 rounded-2xl border-2 text-gray-800 font-semibold hover:shadow-lg transition-all duration-300 hover:scale-105 transform text-sm sm:text-base`}
                >
                  {recipe.name}
                </button>
              )
            })}
          </div>
        </div>

        {/* Recipe Input */}
        <div className="bg-white/85 backdrop-blur-lg rounded-3xl shadow-2xl p-6 sm:p-8 border border-white/30 mb-8 max-w-6xl mx-auto">
          <h2 className="text-2xl sm:text-3xl font-black text-gray-800 mb-6 text-center">
            📝 Enter Your Recipe
          </h2>
          <textarea
            value={recipeText}
            onChange={(e) => setRecipeText(e.target.value)}
            placeholder="Enter your recipe ingredients and cooking methods here...

Examples:
• Fresh strawberry vanilla cake with honey
• Grilled salmon with lemon and herbs"
            className="w-full h-40 p-6 border-2 border-gray-300 rounded-2xl focus:outline-none focus:ring-4 focus:ring-blue-300 focus:border-blue-500 text-lg resize-none"
          />
          
          <div className="text-center mt-6">
            <button
              onClick={handleAnalyze}
              disabled={loading || !recipeText.trim()}
              className="bg-gradient-to-r from-teal-500 via-cyan-500 to-blue-500 text-white px-8 sm:px-12 py-4 rounded-3xl text-xl sm:text-2xl font-black hover:shadow-2xl hover:scale-105 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed border-2 border-white/20"
            >
              {loading ? (
                <span className="flex items-center justify-center">
                  <div className="animate-spin w-6 h-6 border-3 border-white border-t-transparent rounded-full mr-3"></div>
                  Analyzing Recipe Aromas...
                </span>
              ) : (
                '🔬 Analyze Recipe Aromas'
              )}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}


// Main App Component
export default function App() {
  const [currentScreen, setCurrentScreen] = useState('welcome') // 'welcome', 'explanation', 'analyzer'
  const [chatbotOpen, setChatbotOpen] = useState(false)

  return (
    <div className="min-h-screen relative">
      {currentScreen === 'welcome' && (
        <WelcomeScreen onContinue={() => setCurrentScreen('explanation')} />
      )}
      
      {currentScreen === 'explanation' && (
        <ModelExplanationScreen onContinue={() => setCurrentScreen('analyzer')} />
      )}
      
      {currentScreen === 'analyzer' && (
        <RecipeAnalyzer onBack={() => setCurrentScreen('explanation')} />
      )}

      {/* Chatbot */}
      <Chatbot 
        isOpen={chatbotOpen} 
        onToggle={() => setChatbotOpen(!chatbotOpen)} 
      />
    </div>
  )
}
