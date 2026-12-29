---
title: "Tập lồi và sự tách trong vô hạn chiều"
source: content/C17-convex-analysis/01-separation/index.md
source_hash: "76387960"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$, hai tập lồi rời nhau luôn có một siêu phẳng nằm giữa chúng. Trong không gian Hilbert $\ell^2$, điều này không còn đúng, ngay cả với hai không gian con afin đóng. @fig:csep-two-sets cho thấy ba mặt phẳng tọa độ của một cặp như vậy. Trong mỗi mặt phẳng, hai đường thẳng cắt nhau, nhưng các giao điểm không lập thành một vectơ của $\ell^2$. Vậy hai tập rời nhau, và không phiếm hàm tuyến tính liên tục nào tách chúng. Chương này tìm các giả thiết làm cho phép tách đúng trong vô hạn chiều, và các công cụ thay cho tính compact.

::: figure fig:csep-two-sets {fig=c17-csep-two-sets width=0.95}
Các tập $X - c$ (màu mực) và $Y$ (màu nhấn) của @sec:csep-opening trong các mặt phẳng tọa độ $1$ và $2$, $3$ và $4$, $5$ và $6$. Trong mặt phẳng $n$, đường thẳng của $Y$ có độ dốc $2^{-n}$, và nó cắt đường thẳng của $X - c$ tại điểm có tọa độ thứ nhất $-1$.
:::

Chương có bốn công cụ: các cặp đối ngẫu, các điểm trong có được từ định lý Baire hoặc phần trong tựa tương đối, các tập cực, và các nón lùi xa cho tổng đóng và ảnh đóng. Chương kết thúc với các định lý Bishop-Phelps và Krein-Šmulian, vốn cần tính đầy đủ, và bổ đề Farkas với một phép lấy bao đóng.

## Mục tiêu

Sau chương này bạn có thể:

- tách các tập lồi trong một không gian lồi địa phương, và xác định những tôpô lồi địa phương nào có cùng các tập lồi đóng;
- tính phần trong đại số và phần trong tựa tương đối của một tập lồi, và nói chỗ nào cần tính đầy đủ;
- tính các tập cực, nón cực và hàm tựa, và dùng các nón lùi xa để chứng minh rằng một hiệu của các tập lồi đóng, hoặc ảnh của một nón đóng, là đóng;
- chứng minh rằng các điểm tựa trù mật trong biên của một tập con lồi đóng của một không gian Banach;
- kiểm tra một tập con lồi của một không gian đối ngẫu có đóng yếu-sao hay không mà chỉ dùng các tập bị chặn;
- xác định xem một hệ tuyến tính nón có nghiệm hay không, với một chứng chỉ cho mỗi câu trả lời.

## Kiến thức cần có

Từ C4 bạn cần các tập lồi và nón trong $\mathbb{R}^n$ (@def:cvxs-convex-cone, @def:cvxs-dual-cone), các định lý siêu phẳng tách và siêu phẳng tựa (@thm:cvxs-separation, @thm:cvxs-supporting) và bổ đề Farkas (@thm:cvxs-farkas). Từ Chương 4 của N7 bạn cần định lý Hahn-Banach và phiếm hàm Minkowski (@thm:hahn-dominated, @prop:hahn-gauge, @thm:hahn-norming). Từ Chương 7 của N7 bạn cần tôpô yếu và tôpô yếu-sao, các tập cực và định lý Banach-Alaoglu (@def:wtop-weak, @def:wtop-weak-star, @def:wtop-polar, @thm:wtop-alaoglu). Từ Chương 12 của N7 bạn cần các không gian lồi địa phương (@def:lcvx-locally-convex). Từ N3 bạn cần định lý Baire (@cor:baire-category), và từ G1 bạn cần các lưới (@def:fil-net).

Các vô hướng là số thực. Một không gian lồi địa phương là Hausdorff, như trong @def:lcvx-locally-convex. N7 viết $X'$ cho đối ngẫu của một không gian lồi địa phương $X$, còn ta viết $X^*$, như với một không gian định chuẩn. Ta viết $\overline{B}_X = \{ x \in X : \lVert x \rVert \le 1 \}$ cho hình cầu đơn vị đóng của một không gian định chuẩn $X$, và $\overline{\operatorname{conv}}\, A$ cho bao lồi đóng của $A$.
