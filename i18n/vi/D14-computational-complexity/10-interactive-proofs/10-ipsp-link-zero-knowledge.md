---
title: "Liên kết: không tiết lộ tri thức"
source: content/D14-computational-complexity/10-interactive-proofs/10-ipsp-link-zero-knowledge.md
source_hash: "0a3fd6b6"
translator: agent
reviewed_by: ""
---

Mục này dành cho các bạn đọc của C9 Mật mã học. Các chương sau không phụ thuộc vào mục này.

## Điều mà bộ kiểm chứng biết được {#sec:ipsp-link-simulator link=C9}

Cho đến đây ta hỏi liệu một bộ kiểm chứng có thể bị lừa hay không. Mật mã học còn hỏi bộ kiểm chứng biết được gì. Trong @thm:ipsp-gni, một bộ kiểm chứng trung thực không biết thêm gì mới với các đồ thị không đẳng cấu: câu trả lời là đồng xu của chính bộ kiểm chứng, và bộ kiểm chứng đã biết đồng xu này từ trước.

C9 làm cho ý này trở nên chính xác. Một cặp gồm một bên chứng minh và một bộ kiểm chứng như trong @def:zkpf-interactive-proof là *không tiết lộ tri thức* nếu mỗi bộ kiểm chứng chạy trong thời gian đa thức đều đã có thể tự tạo ra cuộc trao đổi mà không cần bên chứng minh (@def:zkpf-zero-knowledge). Ở đó tính đầy đủ có xác suất $1$, và sai số của tính đúng đắn là một hàm của $n$. Điều kiện này phải đúng cả với các bộ kiểm chứng phá vỡ quy tắc. Trong giao thức của ta, một bộ kiểm chứng như vậy có thể gửi một đồ thị thứ ba $H$ mà mình không biết nguồn gốc. Khi đó, nhờ câu trả lời, bộ kiểm chứng này biết thêm một điều gì đó. Một bài tập của chương ấy xét trường hợp này, cho phiên bản của giao thức trong @prop:zkpf-non-isomorphism.

Với hai đồ thị *có* đẳng cấu, song ánh là một chứng chỉ, nhưng làm lộ bí mật. Theo @thm:zkpf-graph-isomorphism, có một giao thức không mắc lỗi này. Bên chứng minh gửi một bản sao ngẫu nhiên $H$ của đồ thị thứ nhất. Bộ kiểm chứng tung một đồng xu công khai, và bên chứng minh đưa ra một song ánh từ $H$ tới đồ thị mà đồng xu chọn. Với một từ thuộc tập, ta có thể tạo ra một cuộc trao đổi như vậy mà không cần bên chứng minh: trước hết là đồng xu, sau đó là bản sao.

::: check chk:ipsp-link-zero-knowledge
1. Với một từ thuộc tập, một bộ kiểm chứng trung thực trong @thm:ipsp-gni có thể viết ra toàn bộ cuộc trao đổi trước khi nói chuyện với bên chứng minh. Bằng cách nào?
2. Hai đồ thị đẳng cấu với nhau. Bộ kiểm chứng chọn đồng xu công khai của mình trước khi bên chứng minh gửi $H$, và nói cho bên chứng minh biết. Điều gì không ổn?
:::
