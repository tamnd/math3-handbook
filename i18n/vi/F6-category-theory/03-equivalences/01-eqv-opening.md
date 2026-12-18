---
title: Hai phạm trù của đại số tuyến tính
source: content/F6-category-theory/03-equivalences/01-eqv-opening.md
source_hash: "af19392f"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường. Đại số tuyến tính hữu hạn chiều có thể được làm trong hai phạm trù. Phạm trù thứ nhất là $\mathrm{Mat}_K$ của Chương 1 (@def:cat-matrices). Các vật của nó là các số $n \ge 0$, và một cấu xạ từ $n$ đến $m$ là một ma trận $m \times n$, với phép hợp thành là phép nhân ma trận. Phạm trù thứ hai là $\mathsf{FinVect}_K$, phạm trù con đầy của $\mathsf{Vect}_K$ có các vật là các không gian hữu hạn chiều. Các cấu xạ của nó là mọi ánh xạ tuyến tính.

## Hàm tử giữa hai phạm trù

Chương 2 đã cho một hàm tử $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$. Nó biến $n$ thành $K^n$ và biến một ma trận $A$ thành ánh xạ $x \mapsto Ax$, và nó đầy đủ và trung thành (@prop:fnt-mat-vect). Vậy trên các cấu xạ, không có gì bị mất và không có gì bị bỏ sót: các ma trận cỡ $m \times n$ chính là các ánh xạ tuyến tính $K^n \to K^m$, tương ứng một đối một.

Trên các vật, hai phạm trù trông khác nhau. $\mathrm{Mat}_K$ có một vật ở mỗi số chiều. $\mathsf{FinVect}_K$ có nhiều vật: mặt phẳng $K^2$, các đa thức bậc nhỏ hơn $2$, mỗi mặt phẳng đi qua $0$ trong $K^3$, và không gian các hàm từ một tập có hai phần tử vào $K$. Các không gian này đều khác nhau, và chúng đều đẳng cấu với nhau, vì hai không gian có cùng số chiều thì đẳng cấu (A1, @thm:isomorphic-iff-dimension). Các vật của $\mathsf{FinVect}_K$ thậm chí tạo thành một lớp thực sự.

Vì vậy không có hàm tử $G \colon \mathsf{FinVect}_K \to \mathrm{Mat}_K$ nào có thể là nghịch đảo của $M$ theo nghĩa của $\mathsf{Cat}$. Nếu $M \circ G$ là hàm tử đồng nhất thì mọi không gian hữu hạn chiều đều là một $K^n$ nào đó. Nhưng mỗi không gian $V$ đẳng cấu với đúng một $K^n$, cụ thể là không gian ứng với $n = \dim V$. Một cách chọn cơ sở của $V$ cho một đẳng cấu như vậy, và cùng với nó là một ma trận cho mỗi ánh xạ tuyến tính. A1 đã chuyển qua lại giữa ánh xạ và ma trận theo đúng cách đó.

## Ba trường hợp khác

Điều tương tự cũng xảy ra ngoài đại số tuyến tính.

1. *Tập hợp.* Phạm trù $\mathsf{FinSet}$ có nhiều tập có ba phần tử. Phạm trù con đầy trên các tập $\{0, 1, \dots, n - 1\}$ có một tập cho mỗi cỡ. Một tập có $n$ phần tử đẳng cấu với $\{0, \dots, n - 1\}$, qua một cách đánh số các phần tử của nó.
2. *Nhóm.* Các nhóm cấp $2$, cùng các đẳng cấu giữa chúng, tạo thành một grupoit. Các vật của nó là nhóm $\{\pm 1\}$, nhóm $\mathbb{Z}/2$, nhóm các phép quay mặt phẳng một góc $0$ và một góc $\pi$, và nhiều nhóm khác. Tất cả đều đẳng cấu với nhau, và mỗi nhóm có đúng một tự đẳng cấu, nên mỗi tập hom có đúng một phần tử. Phạm trù có một vật và một cấu xạ mô tả cùng cấu trúc đó.
3. *Thứ tự.* Một tiền thứ tự có thể có $x \le y$ và $y \le x$ với $x \ne y$, chẳng hạn tập các số nguyên với thứ tự $x \le y$ khi $|x| \le |y|$. Ở đó $-1$ và $1$ là các vật đẳng cấu với nhau. Tập sắp thứ tự bộ phận của các giá trị tuyệt đối $0 < 1 < 2 < \dots$ giữ nguyên thứ tự đó với một vật trong mỗi lớp.

Trong mỗi trường hợp, một phạm trù có nhiều vật đẳng cấu với nhau được so sánh với một phạm trù nhỏ hơn, có ít vật hơn. Một hàm tử đi theo một chiều, còn chiều ngược lại cần một lựa chọn trong mỗi lớp: một cơ sở, một cách đánh số, một đẳng cấu hay một đại diện. Các hợp thành không phải là các hàm tử đồng nhất, nhưng chúng đẳng cấu tự nhiên với các hàm tử đồng nhất. Các mục tiếp theo làm cho điều này chính xác.

::: check chk:eqv-opening
1. Khi $K$ có $q$ phần tử, $\mathrm{Mat}_K$ có bao nhiêu cấu xạ từ $2$ đến $3$? Có bao nhiêu ánh xạ tuyến tính $K^2 \to K^3$?
2. Hãy nêu ba vật khác nhau của $\mathsf{FinVect}_{\mathbb{R}}$ có số chiều $3$.
3. Trong tiền thứ tự của các số nguyên với $x \le y$ khi $|x| \le |y|$, những vật nào đẳng cấu với $3$?
:::
