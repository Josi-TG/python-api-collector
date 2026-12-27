import type { FormEvent } from 'react'

type PostEditFormProps = {
    title: string
    body: string
    updating: boolean
    onTitleChange: (value: string) => void
    onBodyChange: (value: string) => void
    onSubmit: (event: FormEvent<HTMLFormElement>) => void
    onCancel: () => void
}

function PostEditForm({
    title,
    body,
    updating,
    onTitleChange,
    onBodyChange,
    onSubmit,
    onCancel,
}: PostEditFormProps) {
    return (
        <form onSubmit={onSubmit}>
            <input
                value={title}
                onChange={(event) => onTitleChange(event.target.value)}
                required
            />

            <textarea
                value={body}
                onChange={(event) => onBodyChange(event.target.value)}
                required
            />

            <button type="submit" disabled={updating}>
                {updating ? 'Saving...' : 'Save'}
            </button>

            <button type="button" onClick={onCancel}>
                Cancel
            </button>
        </form>
    )
    }

    export default PostEditForm