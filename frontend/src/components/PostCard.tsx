import type { Post } from '../services/postService'

type PostCardProps = {
    post: Post
    onEdit: (post: Post) => void
    onDelete: (id: number) => void
}

function PostCard({ post, onEdit, onDelete }: PostCardProps) {
    return (
        <article className="post">
        <div>
            <h3>{post.title}</h3>
            <p>{post.body}</p>
            <small>User ID: {post.user_id}</small>

            <div>
            <button onClick={() => onEdit(post)}>
                Edit
            </button>

            <button
                className="delete-button"
                onClick={() => onDelete(post.id)}
            >
                Delete
            </button>
            </div>
        </div>
        </article>
    )
}

export default PostCard
