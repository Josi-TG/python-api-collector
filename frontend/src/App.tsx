import { useEffect, useState } from 'react'
import {  createPost,  getPosts, deletePost, updatePost,  type Post, } from './services/postService'
import './App.css'
import PostCard from './components/PostCard'
import PostForm from './components/PostForm'
import PostEditForm from './components/PostEditForm'

function App() {
  const [posts, setPosts] = useState<Post[]>([])
  const [title, setTitle] = useState('')
  const [body, setBody] = useState('')
  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)
  const [error, setError] = useState('')
  const [editingPostId, setEditingPostId] = useState<number | null>(null)
  const [editTitle, setEditTitle] = useState('')
  const [editBody, setEditBody] = useState('')
  const [updating, setUpdating] = useState(false)

  useEffect(() => {
    async function loadPosts() {
      try {
        const data = await getPosts()
        setPosts(data)
      } catch (err) {
        console.error(err)
        setError('Could not load posts.')
      } finally {
        setLoading(false)
      }
    }

    loadPosts()
  }, [])

  async function handleCreatePost(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault()

    if (!title.trim() || !body.trim()) return

    setCreating(true)
    setError('')

    try {
      const newPost = await createPost({
        user_id: 1,
        title: title.trim(),
        body: body.trim(),
      })

      setPosts((currentPosts) => [newPost, ...currentPosts])

      setTitle('')
      setBody('')
    } catch (err) {
      console.error(err)
      setError('Could not create post.')
    } finally {
      setCreating(false)
    }
  }

  async function handleDeletePost(id:number) {
    setError('')

    try {
      await deletePost(id)

      setPosts((currentPosts) => 
        currentPosts.filter((post) => post.id !== id)
      )
    } catch(err) {
      console.error(err)
      setError('Could not delete post.')
    }
  }


  function startEditing(post: Post) {
    setEditingPostId(post.id)
    setEditTitle(post.title)
    setEditBody(post.body)
  }

  async function handleUpdatePost(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault()

    if (editingPostId === null) return
    if (!editTitle.trim() || !editBody.trim()) return

    setUpdating(true)
    setError('')

    try {
      const updatedPost = await updatePost(editingPostId, {
        title: editTitle.trim(),
        body: editBody.trim(),
      })

      setPosts((currentPosts) =>
        currentPosts.map((post) =>
          post.id === updatedPost.id ? updatedPost : post
        )
      )

      setEditingPostId(null)
    } catch (err) {
      console.error(err)
      setError('Could not update post.')
    } finally {
      setUpdating(false)
    }
  }


  if (loading) {
    return <main className="app"><h1>Loading posts...</h1></main>
  }

  return (
    <main className="app">
      <h1>Post Manager</h1>
      <p className="subtitle">Manage your collected posts</p>

      <PostForm
        title={title}
        body={body}
        creating={creating}
        onTitleChange={setTitle}
        onBodyChange={setBody}
        onSubmit={handleCreatePost}
      />

      {error && <p className="error-message">{error}</p>}

      <p className="post-count">{posts.length} posts</p>

      <section className="posts">
        {posts.map((post) => (
          <article className="post" key={post.id}>
            {editingPostId === post.id ? (
              <PostEditForm
                title={editTitle}
                body={editBody}
                updating={updating}
                onTitleChange={setEditTitle}
                onBodyChange={setEditBody}
                onSubmit={handleUpdatePost}
                onCancel={() => setEditingPostId(null)}
              />
            ) : (
              <PostCard
                post={post}
                onEdit={startEditing}
                onDelete={handleDeletePost}
              />
            )}
          </article>
        ))}

        {posts.length === 0 && (
          <p className="empty-message">No posts found.</p>
        )}
      </section>
    </main>
  )
}

export default App
