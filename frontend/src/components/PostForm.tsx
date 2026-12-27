
import type { FormEvent } from 'react'

type PostFormProps = {
    title: string
    body: string
    creating: boolean
    onTitleChange: (value: string) => void
    onBodyChange: (value: string) => void
    onSubmit: (event: FormEvent<HTMLFormElement>) => void
}

function PostForm({
    title,
    body,
    creating,
    onTitleChange,
    onBodyChange,
    onSubmit,
}: PostFormProps) {
    return (
        <form className="post-form" onSubmit={onSubmit}>
            <input
                type="text"
                placeholder="Post title..."
                value={title}
                onChange={(event) => onTitleChange(event.target.value)}
                required
            />

            <textarea
                placeholder="Write your post..."
                value={body}
                onChange={(event) => onBodyChange(event.target.value)}
                required
            />

            <button type="submit" disabled={creating}>
                {creating ? 'Creating...' : 'Create Post'}
            </button>
        </form>
    )
}

export default PostForm
