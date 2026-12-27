export type Post = {
    id: number
    user_id: number
    title: string
    body: string
}

export type PostCreate = {
    user_id: number
    title: string
    body: string
}

export type PostUpdate = {
    title?: string
    body?: string
}

const API_URL = import.meta.env.VITE_API_URL

export async function getPosts(): Promise<Post[]> {
    const response = await fetch(`${API_URL}/posts`)

    if (!response.ok) {
        throw new Error(`Failed to fetch posts: ${response.status}`)
    }

    return response.json()
}

export async function createPost(post: PostCreate): Promise<Post> {
    const response = await fetch(`${API_URL}/posts`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(post),
    })

    if(!response.ok) {
        throw new Error(`Failed to create post: ${response.status}`)
    }

    return response.json()
}

export async function deletePost(id: number): Promise<void> {
    const response = await fetch(`${API_URL}/posts/${id}`, {
        method: 'DELETE',
    })

    if (!response.ok) {
        throw new Error(`Failed to delete post: ${response.status}`)
    }
}

export async function updatePost(id: number, updates: PostUpdate): Promise<Post> {
    const response = await fetch(`${API_URL}/posts/${id}`, {
        method: 'PATCH',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(updates),
    })

    if (!response.ok) {
        throw new Error(`Failed to update post: ${response.status}`)
    }

    return response.json()
}