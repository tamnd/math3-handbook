---
title: "Định lý John"
source: content/G26-convex-geometry/09-john-ellipsoid/index.md
source_hash: "a8490ab7"
translator: agent
reviewed_by: ""
---

Mỗi vật thể lồi có điểm trong chứa đúng một ellipsoid có thể tích lớn nhất, và nằm trong đúng một ellipsoid có thể tích nhỏ nhất. Sau một ánh xạ afin, ellipsoid thứ nhất là hình cầu đơn vị $B$. Fritz John tìm ra điều kiện cho điều này: vật thể phải chạm mặt cầu tại các điểm $u_i$ mang các trọng số $c_i > 0$ sao cho
$$ \sum_i c_i u_i = 0 , \qquad \sum_i c_i u_i u_i^T = I . $$
Đẳng thức thứ hai nói rằng các $u_i$ hoạt động như một cơ sở trực chuẩn: $|x|^2 = \sum_i c_i \langle x, u_i \rangle^2$ với mỗi $x$.

::: figure fig:jhne-triangle {fig=g26-jhne-triangle width=0.85}
Trái: tam giác đều với đường tròn nội tiếp $B$ của nó. Phải: một ánh xạ afin $T$ mang tam giác này đến tam giác có các đỉnh $(0, 0)$, $(4, 0)$ và $(0, 3)$. Đường tròn đi đến hình elip lớn nhất trong tam giác này, và hình elip này chạm các cạnh tại trung điểm của chúng.
:::

@fig:jhne-triangle cho thấy trường hợp đầu tiên. Mục 9.1 tìm hình elip lớn nhất trong một tam giác. Mục 9.2 chứng minh rằng hai ellipsoid tồn tại và duy nhất, và Mục 9.3 chứng minh định lý John với điều kiện ở trên. Từ định lý này, Mục 9.4 suy ra $K \subseteq nB$, và $K \subseteq \sqrt{n} B$ khi $K = -K$. Vậy mỗi chuẩn trên $\mathbb{R}^n$ có khoảng cách Banach-Mazur không quá $\sqrt{n}$ đến chuẩn Euclid.

Các trọng số cũng cho một bất đẳng thức cho tích phân, là bất đẳng thức Brascamp-Lieb hình học của Mục 9.5. Chứng minh của nó chuyển mỗi hàm thành một hàm Gauss bằng một ánh xạ đơn điệu. Mục 9.6 dùng bất đẳng thức này cho tỉ số thể tích $\operatorname{vol}(K)/\operatorname{vol}(\mathcal{E}_K)$: trong các vật thể đối xứng, hình lập phương có tỉ số lớn nhất, và trong mọi vật thể, đơn hình có tỉ số lớn nhất. Từ đó mỗi vật thể có một ảnh afin với diện tích mặt không quá diện tích mặt của một hình lập phương hay một đơn hình đều có cùng thể tích. Mục 9.7 tính ellipsoid nhỏ nhất bao quanh hữu hạn điểm bằng phương pháp Khachiyan, với một cận cho số bước.

## Mục tiêu

Sau chương này bạn có thể:

- tìm hình elip lớn nhất trong một tam giác, một hình chữ nhật hay một nửa hình tròn;
- chứng minh rằng ellipsoid lớn nhất trong một vật thể lồi tồn tại và duy nhất, và làm điều tương tự cho ellipsoid nhỏ nhất bao quanh vật thể đó;
- phát biểu định lý John, kiểm tra điều kiện cho các điểm tiếp xúc và các trọng số cho trước, và chứng minh cả hai chiều;
- chứng minh $K \subseteq nB$ và $K \subseteq \sqrt{n} B$, và tính một vài khoảng cách Banach-Mazur;
- phát biểu và chứng minh bất đẳng thức Brascamp-Lieb hình học, trước hết cho các hàm liên tục dương và sau đó cho mọi hàm khả tích;
- chặn tỉ số thể tích và diện tích mặt của một vật thể lồi;
- chạy phương pháp Khachiyan và chặn số bước của nó.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần định lý Carathéodory (@thm:cvxh-caratheodory), bao lồi của một tập compact (@cor:cvxh-hull-compact), sự tách (@thm:cvxh-separation) và các siêu phẳng tựa (@thm:cvxh-support). Từ Chương 2 bạn cần hàm tựa (@def:cbod-support-function, @prop:cbod-support-rules). Một bài tập dùng khoảng cách Hausdorff (@prop:cbod-metric), định lý chọn Blaschke (@thm:cbod-blaschke) và tính liên tục của thể tích (@prop:cbod-volume). Một hệ quả dùng thể tích hỗn hợp (@def:mixv-mixed-volume, @thm:mixv-rules) và diện tích mặt (@def:mixv-quermassintegral, @lem:mixv-first-variation, @prop:mixv-cone-formula) từ Chương 6.

Từ A1 bạn cần định lý phổ (@thm:spectral-real), các ma trận xác định dương (@thm:positive-definite-tests) và định thức (@thm:det-formula, @thm:det-product, @thm:det-volume). Từ N1 và N2 bạn cần các tập compact (@thm:heine-borel, @thm:bolzano-weierstrass-rn, @thm:extreme-value-rn), bất đẳng thức giữa trung bình cộng và trung bình nhân (@prop:lag-am-gm), định lý hàm ngược (@thm:inverse-function) và thể tích của hình cầu (@thm:volume-ball). Từ N6 bạn cần phép đổi biến (@thm:cvar-change-of-variables, @thm:cvar-linear, @prop:cvar-rotation) và tích phân Gauss (@prop:cvar-gaussian). Bạn cũng cần định lý hội tụ đơn điệu (@thm:mct-monotone, @prop:mct-series), định lý Tonelli (@thm:fub-tonelli), các hàm đơn giản (@thm:mfn-simple-approx), các phiên bản Borel (@prop:mfn-borel-version) và tính chính quy của độ đo Lebesgue (@thm:omeas-regularity).
