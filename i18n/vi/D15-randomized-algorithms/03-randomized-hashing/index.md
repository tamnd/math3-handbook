---
title: "Phép băm: phổ quát, hoàn hảo và chim cu"
source: content/D15-randomized-algorithms/03-randomized-hashing/index.md
source_hash: "eeffcc2a"
translator: agent
reviewed_by: ""
---

Một bảng băm đặt mỗi khóa vào một ô mà một hàm tính ra từ khóa đó. Một hàm cố định có những đầu vào xấu: một đối thủ biết hàm này có thể gửi mọi khóa vào cùng một ô. Một hàm được chọn ngẫu nhiên sau khi các khóa đã cố định thì không có đầu vào xấu. Chương này hỏi việc đó cần bao nhiêu tính ngẫu nhiên, và ta được gì từ nó. Ta được các cận của phép nối chuỗi, các bảng có thời gian tra cứu $O(1)$ trong trường hợp xấu nhất, và các bộ lọc Bloom, lưu một tập với khoảng $1.44\log_2(1/\varepsilon)$ bit cho mỗi khóa.

@fig:hash-months cho thấy một quy tắc cố định trên mười hai tháng. Nó chỉ dùng sáu trong mười ba ô, và có một ô nhận ba tên.

::: figure fig:hash-months {fig=d15-hash-months width=0.8}
Mười hai tháng trong $13$ ô theo quy tắc “tổng các chữ cái theo môđun $13$”. Phía trên mỗi ô là ba chữ cái đầu của tên tiếng Anh của các tháng mà quy tắc đặt vào đó. Sáu ô được dùng (tô màu) và bảy ô rỗng. Ô $3$ chứa ba tên.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng các ánh xạ $x \mapsto ax + b$ trên $\mathbb{F}_p$ tạo thành một họ phổ quát mạnh, và nói điều gì bị mất khi lấy theo môđun $m < p$;
- chứng minh rằng các đa thức bậc nhỏ hơn $k$ trên một trường hữu hạn cho các giá trị độc lập $k$-bộ;
- dựng một bảng băm hoàn hảo của Fredman, Komlós và Szemerédi với ít hơn $4n$ ngăn trong thời gian kỳ vọng $O(n)$;
- từ đồ thị chim cu, quyết định xem có thể đặt một tập khóa vào hai bảng hay không;
- chứng minh rằng băm chim cu với các hàm ngẫu nhiên hoàn toàn và các bảng cỡ $(1 + \varepsilon)n$ có thời gian kỳ vọng $O(1)$ cho mỗi lần chèn;
- chứng minh rằng tỷ lệ cổ điển của một bộ lọc Bloom quá thấp, và chặn sai số;
- chọn số hàm băm của một bộ lọc Bloom, và so sánh bộ nhớ của nó với bộ nhớ nhỏ nhất có thể.

## Kiến thức cần có

Từ D12, Chương 4, bạn cần các [[hash-table|bảng băm]] với nối chuỗi, các họ phổ quát (@def:dst-universal-family), họ $((ax + b) \bmod p) \bmod m$ (@thm:dst-universal) và chi phí kỳ vọng của phép nối chuỗi (@thm:dst-chaining). Từ D4, Chương 11, bạn cần tính độc lập $k$-bộ (@def:drnd-k-wise) và không gian mẫu đa thức (@thm:drnd-polynomial-space). Từ D4, Chương 7, bạn cần bất đẳng thức hiệu bị chặn (@thm:expo-bounded-differences). Từ xác suất, bạn cần cận hợp (@thm:union-bound), tính tuyến tính của kỳ vọng (@thm:linearity-expectation), bất đẳng thức Markov (@thm:markov-inequality) và bất đẳng thức Jensen (@thm:jensen). Bạn cần các trường (@def:field), các [[multigraph|đa đồ thị]], các [[bipartite-graph|đồ thị hai phía]] và các [[connected-component|thành phần liên thông]].
