---
title: "Hàm định giá và định lý Hadwiger"
source: content/G26-convex-geometry/12-valuations/index.md
source_hash: "edd8add3"
translator: agent
reviewed_by: ""
---

Cắt một hình chữ nhật thành các mảnh rồi di chuyển các mảnh. Bạn có thể được một hình vuông có cùng diện tích, và trong mặt phẳng, mỗi đa giác đều biến được theo cách này thành mọi đa giác khác có cùng diện tích. Trong không gian, điều này không đúng. Không thể cắt một hình lập phương và một tứ diện đều có cùng thể tích thành cùng các mảnh. Lý do là một số thứ hai, bất biến Dehn: số này có tính cộng theo các mảnh, và nó bằng không với hình lập phương nhưng khác không với tứ diện. Dehn công bố câu trả lời này cho bài toán thứ ba của Hilbert năm 1901.

::: figure fig:vltn-cut {fig=g26-vltn-cut width=0.95}
Các bước của @thm:vltn-bolyai-gerwien. (a) Một tam giác được cắt qua trung điểm $M$, $N$ của hai cạnh; mảnh phía trên quay một góc $\pi$ quanh $N$. (b) Hình bình hành $P(x)$ là $T \cup Q$, và $P(x + r)$ là $Q \cup (T + (b, 0))$. (c) Một hình chữ nhật và hình bình hành có một cạnh dài $1$.
:::

Thể tích, diện tích mặt và số điểm của một tập hữu hạn đều có cùng một quy tắc cộng. Giá trị trên $K \cup L$ cộng giá trị trên $K \cap L$ bằng giá trị trên $K$ cộng giá trị trên $L$. Một hàm có quy tắc này là một hàm định giá. Các thể tích nội tại $V_0, \dots, V_n$ của Chương 6 là các hàm định giá. Chúng liên tục, và chúng không đổi khi ta di chuyển vật thể bằng một phép dời hình. Định lý Hadwiger nói rằng ngoài chúng ra không có hàm định giá nào khác như vậy. Mỗi hàm định giá liên tục trên các vật thể lồi không đổi dưới các phép dời hình là một tổ hợp tuyến tính của $V_0, \dots, V_n$.

Chương này chứng minh định lý Hadwiger theo con đường của Klain. Bước thứ nhất chỉ ra rằng một hàm định giá bằng không trên các vật thể có số chiều thấp hơn là một bội của thể tích. Sau đó định lý suy ra bằng quy nạp theo số chiều. Nửa thứ hai của chương dùng định lý này làm công cụ. Hai vật thể lồi được đặt ở các vị trí ngẫu nhiên, và giá trị trung bình của $V_j$ của giao của chúng là một tổng các tích của các thể tích nội tại. Đây là công thức động học. Từ công thức này ta được công thức Crofton cho giá trị trung bình của thiết diện bởi các mặt phẳng ngẫu nhiên, và lời giải của bài toán cái kim của Buffon.

## Mục tiêu

Sau chương này bạn có thể:

- cắt một đa giác thành các mảnh ghép lại thành một hình vuông, và quyết định khi nào hai đa giác đồng dư cắt ghép;
- chứng minh rằng một hàm định giá liên tục trên các vật thể lồi mở rộng được cho các hợp hữu hạn, và tính đặc trưng Euler của một hợp;
- tính các bất biến Dehn và chứng minh rằng một hình lập phương và một tứ diện đều không đồng dư cắt ghép;
- chứng minh định lý thể tích Klain và định lý đặc trưng Hadwiger;
- chứng minh công thức động học chính và tìm các hằng số của nó từ các hình cầu;
- dùng công thức Crofton để tìm giá trị trung bình của các thiết diện ngẫu nhiên, chẳng hạn xác suất để một cái kim cắt một đường thẳng.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần các đoạn thẳng trong tập lồi, phần trong tương đối và định lý Helly (@lem:cvxh-segment, @def:cvxh-relative-interior, @thm:cvxh-helly). Từ Chương 2 bạn cần các vật thể lồi, hàm tựa, khoảng cách Hausdorff, chu vi và các vật thể trơn (@def:cbod-convex-body, @prop:cbod-volume, @thm:cbod-blaschke, @def:cbod-support-function, @thm:cbod-support, @prop:cbod-metric, @prop:cbod-operations, @eq:cbod-perimeter, @thm:cbod-polytopes, @def:cbod-smooth-body, @thm:cbod-smooth-approximation, @prop:cbod-differences). Từ Chương 3 bạn cần các mặt và các mặt tối đa của đa diện lồi và các zonotope (@def:pltp-zonotope, @prop:pltp-faces, @thm:pltp-facets, @cor:pltp-operations). Từ Chương 6 bạn cần các thể tích nội tại và giá trị trung bình theo các phép quay (@thm:mixv-rules, @def:mixv-intrinsic-volume, @prop:mixv-intrinsic, @thm:mixv-steiner, @lem:mixv-rotation-measure). Từ Chương 11 bạn cần các zonoid và biến đổi cosin của các hàm chẵn (@sec:mnkp-cosine, @prop:mnkp-even-polynomials, @thm:mnkp-zonoid).

Từ A1 bạn cần cơ sở của không gian vectơ trên một trường (@thm:basis-exists, @sec:other-fields). Từ N2 bạn cần tính compact trong $\mathbb{R}^n$ (@thm:bolzano-weierstrass-rn). Từ N6 bạn cần định lý Fubini, định lý Tonelli và định lý hội tụ bị trội (@thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated).
