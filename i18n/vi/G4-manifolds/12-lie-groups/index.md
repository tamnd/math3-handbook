---
title: Bước đầu về nhóm Lie
source: content/G4-manifolds/12-lie-groups/index.md
source_hash: "6e04b711"
translator: agent
reviewed_by: ""
---

Đường tròn đơn vị $S^1 \subset \mathbb{C}$ là một đa tạp trơn đồng thời là một nhóm, và tích $e^{is} e^{it} = e^{i(s + t)}$ trơn theo cả hai thừa số. Các quaternion đơn vị lập thành mặt cầu $S^3$, cũng vừa là một đa tạp vừa là một nhóm. Các phép quay của không gian lập thành $SO(3)$, mà Chương 1 đã vẽ thành một quả cầu với các điểm biên đối xứng nhau được dán lại (@fig:lgp-opening). Một nhóm đồng thời là một đa tạp, với các phép toán trơn, là một nhóm Lie. Không gian tiếp xúc của nó tại phần tử đơn vị mang một móc, và đối tượng tuyến tính nhỏ bé này chi phối phần lớn nhóm.

::: figure fig:lgp-opening {fig=g4-lgp-opening width=1.0}
Ba nhóm Lie. (a) Đường tròn $S^1$ gồm các số phức đơn vị, với các điểm $e^{2\pi i k/12}$, một nhóm con cấp $12$. (b) Mặt cầu $S^3$ gồm các quaternion đơn vị trong ảnh qua phép chiếu nổi từ $-1$, được vẽ bằng các đường tròn Hopf: mỗi đường tròn là một lớp kề $q \, S^1$ của nhóm con đường tròn $\{ \cos t + \sin t \, i \}$. (c) Nhóm quay $SO(3)$ dưới dạng quả cầu bán kính $\pi$, với một cặp điểm biên đối xứng nhau cùng biểu thị một phép quay.
:::

Mục 12.1 định nghĩa nhóm Lie, đưa ra các ví dụ đầu tiên, và chứng minh rằng mỗi nhóm Lie đều định hướng được và có phân thớ tiếp xúc tầm thường. Mục 12.2 tập hợp các nhóm ma trận của Chương 3 cùng với số chiều và các thành phần của chúng, và chỉ ra rằng $SU(2)$ chính là $S^3$. Mục 12.3 xây dựng đại số Lie từ các trường vectơ bất biến trái và tính nó cho các nhóm ma trận, nơi móc là hoán tử. Mục này kết thúc với các dạng bất biến, dùng để tính các nhóm de Rham của $T^n$ và $S^3$.

Mục 12.4 lấy tích phân các trường bất biến trái thành các nhóm con một tham số và định nghĩa ánh xạ mũ. Với $SO(3)$ đó là công thức Rodrigues, còn với $SL(2, \mathbb{R})$ ánh xạ này không toàn ánh. Mục 12.5 chuyển sang các đồng cấu, chứng minh $\det e^A = e^{\operatorname{tr} A}$, và chứng minh định lý nhóm con đóng cho các nhóm ma trận. Mục 12.6 nghiên cứu các tác động trơn và viết các mặt cầu, các không gian xạ ảnh, các đa tạp Grassmann và mặt phẳng hyperbolic thành thương của các nhóm. Mục 12.7 xây dựng phủ kép $S^3 \to SO(3)$ và chỉ ra rằng vòng lặp gồm các phép quay đến góc $2\pi$ không thể co lại được, trong khi vòng lặp đó đi hai lần thì co được. Mục 12.8 so sánh các nhóm đẳng cự của mặt cầu và của mặt phẳng hyperbolic trong G2.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra rằng một nhóm các ma trận hay các ánh xạ là một nhóm Lie, và tìm số chiều của nó;
- tính các trường bất biến trái của một nhóm nhỏ và đại số Lie của một nhóm ma trận, cùng với các móc của nó;
- tính các hàm mũ trong $\mathfrak{so}(3)$, $\mathfrak{su}(2)$ và $\mathfrak{sl}(2, \mathbb{R})$, và quyết định một phần tử của $SL(2, \mathbb{R})$ có phải là một hàm mũ hay không;
- dùng đạo hàm của một đồng cấu, và tìm đại số Lie của một nhóm con đóng;
- viết một không gian thuần nhất thành một thương $G/H$ và tính số chiều của nó;
- biến một quaternion đơn vị thành một phép quay và ngược lại, và giải thích vì sao $q$ và $-q$ cho cùng một phép quay;
- tính hàm mũ ma trận và phép quay bằng quaternion trên máy tính, và đối chiếu kết quả với các công thức.

## Kiến thức cần có

Chương 1: nhóm quay dưới dạng một quả cầu và công thức Rodrigues. Chương 3: phép ngập, bản đồ lát cắt và các nhóm ma trận dưới dạng tập mức. Chương 5: đường cong tích phân, dòng, các trường liên hệ và móc Lie. Chương 6: phân thớ tiếp xúc tầm thường. Chương 11: định lý Frobenius toàn cục, dùng trong một phác thảo chứng minh. Từ G1, nhóm tôpô và tính liên thông. Từ G2, mô hình hyperboloid và các nhóm đẳng cự của ba mặt phẳng. Từ A1, hàm mũ ma trận. Từ A3, tác động nhóm, quỹ đạo và nhóm con ổn định.
