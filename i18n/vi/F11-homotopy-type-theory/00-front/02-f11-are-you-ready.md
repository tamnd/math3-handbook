---
title: "Bạn đã sẵn sàng chưa?"
source: content/F11-homotopy-type-theory/00-front/02-f11-are-you-ready.md
source_hash: "dacf6d46"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ F7 Lý thuyết kiểu, F4 Toán học hình thức, G5 Tôpô đại số, A3 Nhóm và A2 Đại số tuyến tính nâng cao. Bài có 16 câu hỏi. Hãy làm với bút chì. Phần lớn mọi người cần khoảng 75 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:f11-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương nào của cuốn sách này cần đến mục đó. Câu 1 đến 5 cần từ Chương 1 trở đi, và Câu 6 cần từ Mục 1.5 trở đi. Câu 7 và 8 cần cho các bài tập bằng Lean và cho Chương 12. Câu 9 đến 12 chỉ cần cho các chỗ so sánh với không gian và cho Phần IV. Câu 13 và 14 cần từ Mục 2.8 trở đi, Câu 15 cần cho Chương 8, và Câu 16 cần cho Chương 9.

## Kiểu và hạng thức

Trong các Câu 1 đến 6, $\mathrm{Fin}(n)$ là một kiểu có $n$ phần tử $0, 1, \ldots, n - 1$.

1. Cho $f$ là một hạng thức của kiểu $\prod_{n : \mathbb{N}} \mathrm{Fin}(n + 1)$. Kiểu của $f(3)$ là gì? Hãy đưa ra một $f$ như vậy. Vì sao $f$ không phải là một hạng thức của một kiểu $\mathbb{N} \to \mathrm{Fin}(k)$ với một $k$ cố định?
2. Hãy liệt kê các phần tử của kiểu $\sum_{n : \mathrm{Fin}(3)} \mathrm{Fin}(n + 1)$. Có bao nhiêu phần tử? Hai phép chiếu của phần tử $(2, 1)$ là gì, và kiểu của chúng là gì?
3. Hãy định nghĩa ánh xạ $d : \mathbb{N} \to \mathbb{N}$ bằng hàm đệ quy nguyên thủy của $\mathbb{N}$, sao cho $d(0) \equiv 0$ và $d(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(d(n)))$. Sau đó tính $d(2)$ từng bước, và nêu tên quy tắc mà mỗi bước dùng.
4. Hãy dùng hàm khử $J$ của kiểu đồng nhất để chứng minh rằng từ $x = y$ suy ra $y = x$. Hãy nêu động cơ, và hạng thức cho trường hợp $\mathrm{refl}_x$. Ánh xạ của bạn đưa $\mathrm{refl}_x$ tới đâu?
5. Cho $P : A \to \mathcal{U}$ là một họ kiểu và cho $p : a = b$ là một đường trong $A$. Kiểu của ánh xạ $\mathrm{transport}^P(p, -)$ là gì? Ánh xạ này là gì khi $p$ là $\mathrm{refl}_a$, và vì sao?
6. Hãy tìm vũ trụ nhỏ nhất chứa kiểu $\mathbb{N} \to \mathcal{U}_0$, và vũ trụ nhỏ nhất chứa $\mathcal{U}_1 \times \mathbb{N}$. Vì sao không vũ trụ $\mathcal{U}$ nào có phần tử $\mathcal{U}$?

## Lean

7. Trong Lean, cho `h : a = b`, với `a b : Nat`. Hãy viết một hạng thức của kiểu `b = a` bằng `Eq.rec`, và nêu động cơ của nó. Sau đó viết một hạng thức ngắn hơn bằng `▸`.
8. Trong Lean, cho `r` là quan hệ trên `Int` với `r m n` khi `m - n` là số chẵn, và cho `Q` là thương theo `r`. `Q` có bao nhiêu phần tử? Hàm nào chứng minh `⟦1⟧ = ⟦3⟧`, và bạn phải đưa gì cho nó? Trong hai ánh xạ `n ↦ n % 2` và `n ↦ n` từ `Int` tới `Int`, từ ánh xạ nào ta được một ánh xạ đi ra từ `Q` nhờ `Quotient.lift`?

## Không gian

9. Cho $f, g : X \to \mathbb{R}^2$ là các ánh xạ liên tục từ một không gian $X$. Chứng minh rằng $f$ và $g$ đồng luân. Hãy đưa ra đồng luân đó.
10. Nhóm cơ bản của đường tròn là $\mathbb{Z}$. Số nguyên nào ứng với vòng $t \mapsto e^{2\pi i \cdot 3t}$? Một sợi dây quấn ba lần quanh một chiếc cột, rồi năm lần theo chiều ngược lại, rồi một lần theo chiều ban đầu. Số nguyên nào ứng với vòng của sợi dây?
11. Cho $p : S^1 \to S^1$ là ánh xạ phủ $z \mapsto z^3$. Thớ trên $1$ có bao nhiêu điểm? Hãy nâng vòng $t \mapsto e^{2 \pi i t}$ thành một đường bắt đầu tại $1$. Đường nâng này kết thúc ở đâu? Ảnh của ánh xạ mà $p$ cho trên các nhóm cơ bản là gì?
12. Hãy tính đồng điều đơn hình của biên của một tam giác: ba đỉnh và ba cạnh. Sau đó thêm chính tam giác đó, xem như một 2-đơn hình, và tính lại đồng điều.

## Nhóm và dãy khớp

13. Nhóm $S_3$ tác động lên tập hợp $\{1, 2, 3\}$. Hãy tìm quỹ đạo và nhóm con ổn định của điểm $1$. Hãy kiểm tra định lý quỹ đạo-nhóm con ổn định trên chúng.
14. Hãy tìm hạt nhân của đồng cấu dấu $S_3 \to \{1, -1\}$. Sau đó tìm mọi đồng cấu từ $\mathbb{Z}/3$ tới $\mathbb{Z}/2$.
15. Trong nhóm tự do trên $a$ và $b$, hãy rút gọn từ $a b b^{-1} a^{-1} a b a$. Chứng minh rằng $ab \ne ba$ trong nhóm này.
16. Cho $i : \mathbb{R} \to \mathbb{R}^2$ là $x \mapsto (x, x)$, và cho $q : \mathbb{R}^2 \to \mathbb{R}$ là $(x, y) \mapsto x - y$. Chứng minh rằng dãy $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R} \to 0$ với các ánh xạ này là khớp.
