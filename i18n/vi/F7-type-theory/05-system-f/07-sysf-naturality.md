---
title: "Liên kết: tính tự nhiên"
source: content/F7-type-theory/05-system-f/07-sysf-naturality.md
source_hash: "39bb212d"
translator: agent
reviewed_by: ""
---

Mục này gặp F6. Nó đọc định lý miễn phí của danh sách như hình vuông của một phép biến đổi tự nhiên. Các chương sau không phụ thuộc vào nó.

## Các định lý miễn phí và các phép biến đổi tự nhiên {#sec:sysf-link-f6 link=F6}

Trong F6, một hàm tử $F$ tác động lên các vật và lên các cấu xạ (@def:fnt-functor), và một phép biến đổi tự nhiên $\alpha \colon F \Rightarrow G$ là một họ các cấu xạ $\alpha_X \colon F(X) \to G(X)$ với $G(f) \circ \alpha_X = \alpha_Y \circ F(f)$ với mọi $f \colon X \to Y$ (@def:fnt-natural). Các danh sách hữu hạn cho một hàm tử $\mathrm{List} \colon \mathsf{Set} \to \mathsf{Set}$: nó gửi một tập $S$ tới tập các danh sách hữu hạn gồm các phần tử của $S$, và một hàm $f$ tới hàm áp dụng $f$ lên từng phần tử. Phép đảo ngược danh sách, lấy trên mọi tập $S$, là một họ $\mathrm{rev}_S$, và hình vuông
$$ \mathrm{List}(f) \circ \mathrm{rev}_S = \mathrm{rev}_T \circ \mathrm{List}(f) \qquad (f \colon S \to T) $$
đúng, vì cả hai vế đều gửi $[s_1, \dots, s_n]$ tới $[f(s_n), \dots, f(s_1)]$. Vậy $\mathrm{rev}$ là một phép biến đổi tự nhiên từ $\mathrm{List}$ vào chính nó.

@prop:sysf-map là cùng hình vuông đó bên trong Hệ F. Kiểu $\mathrm{List}\,B$ đóng vai trò của $\mathrm{List}(S)$, hạng thức $\mathrm{map}\,[B]\,[C]\,f$ đóng vai trò của $\mathrm{List}(f)$, và các thể hiện $r\,[B]$ của một hạng thức $r$ có kiểu $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ đóng vai trò của các thành phần. Mệnh đề nói rằng hình vuông giao hoán trên mọi danh sách chuẩn, sai khác việc dựng lại kết quả, và @fig:sysf-free-theorem vẽ nó cho $\mathrm{rev}$. Khác biệt so với trường hợp tập hợp nằm ở chỗ hình vuông đến từ đâu. Với tập hợp, ta kiểm tra nó bằng tay cho từng họ, và nhiều họ hàm $\mathrm{List}(S) \to \mathrm{List}(S)$ không tự nhiên: một họ sắp xếp các danh sách số và không đổi các danh sách khác thì không thỏa nó. Trong Hệ F, tính tham số cho hình vuông với mọi hạng thức có kiểu đó.

Không thể đọc hình vuông trong $\mathsf{Set}$ cho toàn bộ Hệ F, vì theo @thm:sysf-reynolds các kiểu không có mô hình ở đó. Các mô hình của tính đa hình trong đó mọi hạng thức có kiểu $\forall X.F(X) \to G(X)$ cho một phép biến đổi tự nhiên được dựng từ các phạm trù khác, và chúng nằm ngoài tập sách này.
