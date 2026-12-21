---
title: Tôpô yếu, tôpô yếu-sao và định lý Banach-Alaoglu
source: content/N7-functional-analysis/07-weak-topologies/index.md
source_hash: "8da58054"
translator: agent
reviewed_by: ""
---

Trong $\ell^2$, các vectơ đơn vị $e_1, e_2, \ldots$ có chuẩn $1$, và $\lVert e_n - e_m \rVert = \sqrt2$ với $n \ne m$. Vậy không có dãy con nào của $(e_n)$ hội tụ. Nhưng với mỗi $y \in \ell^2$ cố định, các số $\langle e_n, y \rangle = y_n$ dần tới $0$. @fig:wtop-opening minh họa các số này với $y = (1, \frac12, \frac13, \ldots)$. Mỗi phép đo $e_n$ bằng một phiếm hàm cố định đều dần tới $0$, và chỉ có chuẩn là vẫn lớn. Chương này biến nhận xét đó thành một tôpô.

::: figure fig:wtop-opening {fig=n7-wtop-opening width=0.95}
Trái: các tọa độ đầu tiên của $e_1$, $e_4$ và $e_{16}$, mỗi vectơ là một cột duy nhất có chiều cao $1$ ở một vị trí về sau. Phải: các giá trị ghép cặp $\langle e_n, y \rangle$ với $y_k = 1/k$, với $n = 1, \dots, 20$. Chúng dần tới $0$, trong khi $\lVert e_n \rVert = 1$ với mỗi $n$.
:::

Một dãy bị chặn của $\mathbb{R}^m$ có một dãy con hội tụ. Trong một không gian định chuẩn vô hạn chiều, điều này sai, vì hình cầu đơn vị đóng không compact. Tôpô yếu của một không gian định chuẩn $X$ có ít tập mở hơn tôpô chuẩn, nên nó có nhiều tập compact hơn và nhiều dãy hội tụ hơn. Tôpô yếu-sao làm điều tương tự trên đối ngẫu $X^*$. Định lý Banach-Alaoglu chứng minh rằng hình cầu đơn vị đóng của $X^*$ compact đối với tôpô này. Tính compact đó cho các giá trị nhỏ nhất của các phiếm hàm lồi, các độ đo bất biến của các ánh xạ, và các điểm cực biên của định lý Krein-Milman.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một dãy có hội tụ yếu hay không, nhờ các không gian đối ngẫu của các Chương 2 và 3, và thấy vì sao một dãy hội tụ yếu không nhất thiết hội tụ theo chuẩn;
- mô tả các lân cận của tôpô yếu, và chỉ ra rằng các tập lồi đóng là đóng yếu;
- tìm các giới hạn yếu-sao của các độ đo trong đối ngẫu của $C(K)$;
- chứng minh định lý Banach-Alaoglu bằng định lý Tychonoff, và trích ra các dãy con hội tụ yếu-sao trong đối ngẫu của một không gian khả li;
- đặc trưng các không gian phản xạ bằng tính compact yếu của hình cầu đơn vị đóng, và tìm các giá trị nhỏ nhất bằng phương pháp trực tiếp;
- tìm các điểm cực biên, chứng minh định lý Krein-Milman, và dùng nó để chỉ ra rằng một không gian không đẳng cự với một không gian đối ngẫu nào.

## Kiến thức cần có

Từ G1 bạn cần tôpô đầu và tôpô tích (@def:tmap-initial, @def:spq-product), các lưới (@def:fil-net, @thm:fil-closure-nets) và định lý Tychonoff (@thm:tych-tychonoff). Từ N3 bạn cần sự kiện hình cầu đơn vị đóng của một không gian vô hạn chiều không compact (@cor:nsp-compact-ball), và định lý Stone-Weierstrass (@thm:sw-stone-weierstrass). Từ N6 bạn cần đối ngẫu của $C(K)$ qua các độ đo Radon có dấu (@thm:rmk-dual). Từ Chương 4 bạn cần các định lý tách và song đối ngẫu (@thm:hahn-separation-strict, @cor:hahn-closed-convex, @def:hahn-bidual), và từ Chương 6 bạn cần các không gian phản xạ (@def:refl-reflexive).

Các vô hướng là số thực. Trong chương này, chữ $K$ là một không gian compact, không phải toán tử của sợi dây. Ta viết $\overline{B}_X = \{ x \in X : \lVert x \rVert \le 1 \}$ cho hình cầu đơn vị đóng của một không gian định chuẩn $X$.
