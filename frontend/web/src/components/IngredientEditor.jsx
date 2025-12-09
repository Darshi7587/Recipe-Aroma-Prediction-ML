import React from 'react'
import { DragDropContext, Droppable, Draggable } from 'react-beautiful-dnd'

export default function IngredientEditor({ingredients, setIngredients, steps, setSteps}){
  const updateAt = (i, val)=>{
    const copy = [...ingredients]
    copy[i] = val
    setIngredients(copy)
  }
  const add = ()=> setIngredients([...ingredients,''])
  const remove = (i)=> setIngredients(ingredients.filter((_,j)=>j!==i))

  function handleOnDragEnd(result) {
    if (!result.destination) return;
    const items = Array.from(ingredients);
    const [reorderedItem] = items.splice(result.source.index, 1);
    items.splice(result.destination.index, 0, reorderedItem);
    setIngredients(items);
  }

  return (
    <div className='bg-white p-4 rounded shadow'>
      <h2 className='font-semibold mb-2'>Ingredients</h2>
      <DragDropContext onDragEnd={handleOnDragEnd}>
        <Droppable droppableId='ings'>
          {(provided)=>(
            <div {...provided.droppableProps} ref={provided.innerRef}>
              {ingredients.map((ing,i)=> (
                <Draggable key={i} draggableId={'ing-'+i} index={i}>
                  {(prov)=>(
                    <div className='flex gap-2 items-center mb-2' ref={prov.innerRef} {...prov.draggableProps} {...prov.dragHandleProps}>
                      <input className='border p-2 flex-1 rounded' value={ing} onChange={(e)=>updateAt(i,e.target.value)} />
                      <button className='px-2 py-1 bg-red-500 text-white rounded' onClick={()=>remove(i)}>Remove</button>
                    </div>
                  )}
                </Draggable>
              ))}
              {provided.placeholder}
            </div>
          )}
        </Droppable>
      </DragDropContext>

      <div className='mt-2'>
        <button className='px-3 py-1 bg-green-600 text-white rounded' onClick={add}>Add Ingredient</button>
      </div>

      <h2 className='font-semibold mt-4 mb-2'>Steps / Notes</h2>
      <textarea className='w-full border p-2 rounded' value={steps} onChange={(e)=>setSteps(e.target.value)} rows={4}></textarea>
    </div>
  )
}
