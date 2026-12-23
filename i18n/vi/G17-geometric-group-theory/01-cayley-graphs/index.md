---
title: "Đồ thị Cayley và mêtric từ"
source: content/G17-geometric-group-theory/01-cayley-graphs/index.md
source_hash: "cb3e8d3c"
translator: agent
reviewed_by: ""
---

Bạn có thể đi trên các số nguyên bằng các bước có độ dài $1$, hoặc bằng các bước có độ dài $2$ và $3$. Khi nhìn gần, hai đồ thị của hai cách đi này trông khác nhau. Đồ thị thứ nhất là một đường thẳng, còn đồ thị thứ hai là một dải gồm các cạnh cắt nhau (@fig:wmet-opening). Khi nhìn từ xa, cả hai trông như một đường thẳng dài. Chương này cho mỗi nhóm hữu hạn sinh một khoảng cách, và hỏi bạn có thể đọc được từ khoảng cách ấy những sự kiện nào về nhóm.

::: figure fig:wmet-opening {fig=g17-wmet-opening width=1.0}
Hai đồ thị Cayley của $\mathbb{Z}$, từ $-7$ đến $7$. (a) Phần tử sinh $1$. (b) Các phần tử sinh $2$ và $3$, với nét liền cho $2$ và nét đứt cho $3$. Các số dưới các điểm là các khoảng cách từ $0$. Đường đi đậm trong (b) đi từ $0$ đến $7$ trong ba bước.
:::

Các đồ thị Cayley của A3 và các phủ của G5 trở thành công cụ ở đây. Các hệ thức biến thành các vòng khép kín và các đĩa, còn các nhóm con chỉ số hữu hạn biến thành các phủ hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ dài từ và các hình cầu, và so sánh các mêtric của hai tập phần tử sinh;
- nhận ra một đồ thị Cayley nhờ một nhóm tác động lên nó;
- dựng phức Cayley của một phép trình bày, và dùng nó cho các nhóm con chỉ số hữu hạn;
- tìm diện tích của một từ, và nói hàm Dehn cho biết gì về bài toán từ;
- tính toán trong nhóm Heisenberg, nhóm người thắp đèn và nhóm $BS(1, 2)$, và tìm các nhóm con bị méo;
- chứng minh một nhóm là hữu hạn thặng dư, và dùng điều đó để quyết định bài toán từ.

## Kiến thức cần có

Từ A3 bạn cần lớp kề và đồ thị Cayley (@def:cos-cayley-graph, @prop:cos-words), nhóm tự do (@def:pres-free-group, @thm:pres-universal), phép trình bày (@def:pres-presentation, @thm:pres-dyck) và bài toán từ (@def:pres-word-problem). Từ G5 bạn cần đồ thị xem như không gian (@def:svk-graph, @thm:svk-graph-free), việc dán các đĩa (@thm:svk-attach-cell) và không gian phủ (@def:covr-covering, @prop:covr-injective, @thm:covr-orbit).

Trong cuốn sách này, $G$ là một nhóm, $1$ là phần tử đơn vị của nó, và $S$ là một tập phần tử sinh, hữu hạn trừ khi ta nói khác. Nhóm tự do trên $S$ là $F(S)$, và $F_n$ là nhóm tự do hạng $n$. Các chữ cái $a$ và $b$ là các phần tử sinh của $F_2$. Các nhóm tác động từ bên trái, và $[x, y] = xyx^{-1}y^{-1}$.
