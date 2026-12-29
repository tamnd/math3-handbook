---
title: "Toán tử đơn điệu và ánh xạ gần kề"
source: content/C17-convex-analysis/05-monotone-operators/index.md
source_hash: "a65114fc"
translator: agent
reviewed_by: ""
---

Cho $A(x_1, x_2) = (-x_2, x_1)$ là phép quay mặt phẳng một góc vuông. Không điểm duy nhất của nó là $0$. Bước hiện $x \mapsto x - \lambda A x$ đẩy mỗi điểm ra xa $0$, còn bước ẩn, tức là giải $y + \lambda A y = x$, kéo điểm đó về phía $0$ (@fig:mxmn-spiral). Ánh xạ $A$ không là gradient của hàm nào, và ở đây cũng không có hàm lồi nào. Vậy bước thứ hai hiệu quả vì một lý do khác.

::: figure fig:mxmn-spiral {fig=c17-mxmn-spiral width=0.7}
Mười bước hiện $x_k = x_{k-1} - \lambda A x_{k-1}$ (tô màu) và mười bước ẩn $x_k + \lambda A x_k = x_{k-1}$ (màu đen) cho phép quay $A$, với $\lambda = 0.5$ và $x_0 = (1, 0)$. Dãy thứ nhất xoắn ra xa tới chuẩn $1.25^5 = 3.05$, và dãy thứ hai xoắn vào trong tới chuẩn $1.25^{-5} = 0.33$.
:::

Lý do là tính đơn điệu: $\langle A x - A y, x - y \rangle \ge 0$. Chương này nghiên cứu các toán tử đơn điệu trên một [[hilbert-space|không gian Hilbert]]. Những toán tử mà đồ thị không thể nới thành một đồ thị đơn điệu lớn hơn là các toán tử đơn điệu cực đại. Với chúng, bước ẩn xác định ở mọi nơi và không bao giờ làm tăng khoảng cách. [[subdifferential|Các dưới vi phân]] của các hàm trong $\Gamma_0(H)$ là những ví dụ, và các bước ẩn của chúng là các [[proximal-operator|ánh xạ gần kề]] của C4. Ta chứng minh rằng tổng của các toán tử như vậy là cực đại dưới một điều kiện về các miền hữu hiệu, và giải các bài toán biên phi tuyến trên một không gian phản xạ. Sau đó ta chứng minh sự hội tụ yếu của phương pháp điểm gần kề, của phương pháp gồm các bước tiến và bước lùi, và của phương pháp Douglas và Rachford. Chương kết thúc với dòng $u' + A u \ni 0$, giới hạn của các bước ẩn khi cỡ bước dần tới $0$.

Các chương trình nằm trong `examples/C17/splitting/`.

## Mục tiêu

Sau chương này bạn có thể:

- xác định một toán tử có đơn điệu hay đơn điệu cực đại hay không, và dùng hàm Fitzpatrick cùng định lý Minty;
- tính các giải thức và các xấp xỉ Yosida, và dùng sự tương ứng với các ánh xạ không giãn chặt;
- chứng minh rằng $\partial f$ đơn điệu cực đại với $f \in \Gamma_0(H)$, và khôi phục $f$ từ $\partial f$;
- xác định khi nào một tổng của các toán tử đơn điệu cực đại là cực đại, và giải các bất đẳng thức biến phân;
- giải các phương trình $A u = h$ với $A$ đơn điệu và cưỡng bức trên một không gian phản xạ;
- chứng minh sự hội tụ yếu của các phép lặp điểm bất động và của các phương pháp tách bằng tính đơn điệu Fejér và bổ đề Opial;
- xây dựng dòng của một toán tử đơn điệu cực đại, và chặn mức giảm của $f$ dọc theo dòng của $\partial f$.

## Kiến thức cần có

Từ Chương 2, bạn cần lớp $\Gamma_0(X)$ (@def:lcvf-gamma-zero), các cận dưới afin (@thm:lcvf-affine), tính liên tục trên một không gian Banach (@thm:lcvf-core), tính nửa liên tục dưới yếu (@prop:lcvf-weak-lsc) và sự tồn tại của điểm cực tiểu (@cor:lcvf-minimizer). Từ Chương 3, bạn cần dưới vi phân (@def:cvsd-subdifferential) và tính trù mật của các điểm có dưới gradient (@cor:cvsd-dense-domain). Từ Chương 4, bạn cần định lý Fenchel-Rockafellar (@thm:frdl-fenchel-rockafellar). Từ N7, bạn cần định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), cơ sở trực chuẩn (@thm:hilb-separable), hội tụ yếu (@prop:wtop-bounded, @thm:wtop-mazur, @thm:wtop-reflexive-ball) và định lý Brouwer (@lem:fred-brouwer-convex). Từ N6, bạn cần định lý cơ bản của giải tích cho tích phân Lebesgue (@thm:ldiff-ftc). C4 trình bày các ánh xạ gần kề trong $\mathbb{R}^n$ (@def:prox-operator, @def:prox-firmly-nonexpansive, @def:prox-moreau-envelope).

Mọi không gian vectơ đều là không gian thực. Trong chương này, $H$ là một không gian Hilbert thực với tích trong $\langle \cdot, \cdot \rangle$ và chuẩn $\lVert \cdot \rVert$. Nó không nhất thiết khả li. Ta viết $x_n \rightharpoonup x$ cho hội tụ yếu, và $P_C$ cho phép chiếu lên một tập lồi đóng khác rỗng $C$ (@thm:lsp-projection). Mọi không gian Hilbert đều phản xạ (@sec:refl-reflexive), nên các dãy bị chặn trong $H$ có các dãy con hội tụ yếu theo @thm:wtop-reflexive-ball.
