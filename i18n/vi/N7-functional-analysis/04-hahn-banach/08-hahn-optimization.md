---
title: 'Liên kết: phép tách trong tối ưu hóa'
source: content/N7-functional-analysis/04-hahn-banach/08-hahn-optimization.md
source_hash: "dedda4b2"
translator: agent
reviewed_by: ""
---

Cuốn sách về tối ưu hóa chứng minh các định lý tách trong $\mathbb{R}^n$ và xây dựng đối ngẫu của các bài toán quy hoạch lồi trên đó. Mục này so sánh các chứng minh ở đó với các chứng minh của chương này, và chỉ ra điều gì thay đổi khi số chiều vô hạn. Các chương sau không phụ thuộc vào mục này.

## Phép tách trong $\mathbb{R}^n$ và trong không gian định chuẩn {#sec:hahn-link-c4 link=C4}

C4, Chương 1, tách một điểm $y$ khỏi một tập lồi đóng khác rỗng $C$ trong $\mathbb{R}^n$ bằng điểm gần nhất $x = P_C(y)$ (@thm:cvxs-separation). Pháp tuyến của [[separating-hyperplane|siêu phẳng tách]] là $y - x$. Đây là @cor:hahn-closed-convex trong $\mathbb{R}^n$, và @alg:hahn-separate dùng cùng ý tưởng đó. Trong một không gian Hilbert, điểm gần nhất của Chương 2 cho cùng chứng minh. Một không gian định chuẩn tổng quát không nhất thiết có điểm gần nhất, như @ex:bsp-no-nearest cho thấy trong $c_0$, và phiếm hàm Minkowski thay thế vai trò của nó.

C4 cũng tách hai tập lồi rời nhau khác rỗng bất kỳ trong $\mathbb{R}^n$, không ngặt, mà không cần điều kiện mở hay đóng nào (@prop:cvxs-disjoint-separation). Khi số chiều vô hạn, điều này sai. Không gian con trù mật $c_{00}$ của $\ell^2$ và một điểm nằm ngoài nó là rời nhau và lồi, nhưng không có siêu phẳng đóng nào tách chúng (@ex:hahn-dense-subspace). Trong $\mathbb{R}^n$, một tập lồi khác rỗng có điểm trong tương đối với bao afin của nó, và C4 dùng các điểm đó. Khi số chiều vô hạn, ta cần một điểm trong của chính tập đó, như trong @thm:hahn-separation-open.

Định lý [[supporting-hyperplane|siêu phẳng tựa]] của C4 (@thm:cvxs-supporting) có cùng dạng trong một không gian định chuẩn, với một tập lồi $C$ có điểm trong. Nếu $x_0$ là một điểm biên của $C$, hãy áp dụng @thm:hahn-separation-open cho phần trong của $C$ và tập $\{ x_0 \}$. Phần trong của một tập lồi là lồi, và siêu phẳng đóng $f = f(x_0)$ tựa vào $C$ tại $x_0$. Các phiếm hàm đạt chuẩn của @thm:hahn-norming là các siêu phẳng tựa của một hình cầu.

C4 chứng minh bổ đề Farkas (@thm:cvxs-farkas) bằng cách tách $b$ khỏi nón $\{ A x : x \ge 0 \}$. Nón này đóng (@prop:cvxs-cone-closed), và chứng minh dựa vào điều đó. Vậy bổ đề Farkas là @cor:hahn-closed-convex, áp dụng cho nón lồi đóng $\{ A x : x \ge 0 \}$ trong $\mathbb{R}^m$ và điểm $b$. Khi số chiều vô hạn, ảnh của một nón đóng qua một toán tử bị chặn không nhất thiết đóng, và bổ đề có thể sai. Trên $\ell^2$, đặt $T x = (x_k/k)_k$ và $b = (1/k)_k$. Phương trình $T x = b$ với $x \ge 0$ đòi hỏi $x = \mathbf{1}$, mà phần tử này không thuộc $\ell^2$. Hệ còn lại đòi hỏi một $y$ với $T^* y = (y_k/k)_k \ge 0$ và $\langle b, y \rangle < 0$. Nhưng $T^* y \ge 0$ buộc $y \ge 0$, và khi đó $\langle b, y \rangle = \sum_k y_k/k \ge 0$. Vậy không hệ nào có nghiệm.

Định lý đối ngẫu của quy hoạch tuyến tính (@thm:lpsx-duality) dựa trên bổ đề Farkas. Định lý đối ngẫu mạnh cho các bài toán quy hoạch lồi (@thm:ldual-strong-duality) giả thiết [[slater-condition|điều kiện Slater]]: có một điểm chấp nhận được với $g_i < 0$ với mọi $i$. Trong chứng minh, điểm này cho một trong hai tập lồi một điểm trong, để phép tách không tầm thường. Các bài toán quy hoạch trong số chiều vô hạn, chẳng hạn các bài toán điều khiển tối ưu trong $L^2$, dùng cùng lập luận với @thm:hahn-separation-open thay cho phép tách của C4. [[fenchel-duality|Đối ngẫu Fenchel]] (@thm:ldual-fenchel) cũng chuyển sang theo cùng cách đó, khi một trong hai hàm liên tục tại một điểm mà ở đó hàm kia hữu hạn. C17 Giải tích lồi xây dựng trên chương này: nó bắt đầu từ phép tách trong số chiều vô hạn và phát triển các liên hợp lồi, dưới vi phân và đối ngẫu Fenchel.

::: check chk:hahn-link-c4
1. Cho $A$ là một ma trận $m \times n$ và $b \notin \{ A x : x \ge 0 \}$. Dùng @cor:hahn-closed-convex để tìm một $y \in \mathbb{R}^m$ với $A^T y \ge 0$ và $\langle b, y \rangle < 0$.
2. Với toán tử $T x = (x_k/k)_k$ trên $\ell^2$, chứng minh rằng ảnh của $T$ trù mật trong $\ell^2$ nhưng không đóng.
3. Phép tách hai tập lồi rời nhau trong $\mathbb{R}^n$ có cần một điểm trong ở một trong hai tập không?
:::
