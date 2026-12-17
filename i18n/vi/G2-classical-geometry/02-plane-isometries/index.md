---
title: Các phép đẳng cự của mặt phẳng
source: content/G2-classical-geometry/02-plane-isometries/index.md
source_hash: "1d3c0251"
translator: agent
reviewed_by: ""
---

Vẽ một tam giác trên một tờ giấy, và dời một bản sao của nó đến một chỗ khác trên tờ giấy. Bản sao có thể được trượt, xoay hoặc lật lại, nhưng các cạnh và các góc của nó không đổi. @fig:hax-opening của Chương 1 đã dùng những phép dời như vậy mà không nói một lời nào: Euclid chứng minh các trường hợp bằng nhau của ông bằng cách đặt một tam giác lên một tam giác khác. Chương này nghiên cứu chính các phép dời đó. @fig:ipl-opening cho thấy một tam giác và bốn ảnh của nó.

::: figure fig:ipl-opening {fig=g2-ipl-opening width=0.95}
Một tam giác $T$ và các ảnh của nó qua bốn loại phép đẳng cự của mặt phẳng. Một phép tịnh tiến trượt nó, một phép quay xoay nó quanh một điểm $P$, và một phép phản xạ lật nó qua một đường thẳng $\ell$. Một phép đối xứng trượt lật nó qua $\ell$ và trượt nó dọc theo $\ell$. Loại thứ năm, ánh xạ đồng nhất, giữ nó tại chỗ. Dấu chấm đánh dấu một đỉnh và ảnh của nó. Trong (c) và (d), ảnh có hướng ngược lại.
:::

Một phép đẳng cự của mặt phẳng là một ánh xạ giữ nguyên khoảng cách giữa hai điểm bất kỳ. Ta chứng minh rằng mỗi phép đẳng cự là một tích của nhiều nhất ba phép phản xạ qua các đường thẳng. Đây là trường hợp đầu tiên của định lý kết thúc cuốn sách, nơi cùng phát biểu đó đúng trên mặt cầu và trong mặt phẳng hyperbolic. Với tọa độ, một phép đẳng cự là một ánh xạ $x \mapsto Ax + b$ với một ma trận trực giao $A$. Các phép đẳng cự tạo thành một nhóm, nhóm Euclid $E(2)$, và từ hai dạng đó ta tìm được năm loại phần tử của nó, các lớp liên hợp của nó và các nhóm con hữu hạn của nó. Các nhóm con hữu hạn là cyclic hoặc nhị diện, nên nhóm đối xứng của một hoa văn bị chặn là một trong các nhóm của A3. Sau đó chương cho phép thay đổi kích thước, với các phép đồng dạng, và kết thúc bằng một chương trình tìm loại của một phép đẳng cự và các phép phản xạ của nó.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một phép đẳng cự của mặt phẳng được xác định bởi ảnh của ba điểm không nằm trên một đường thẳng;
- viết mỗi phép đẳng cự của mặt phẳng thành một tích của nhiều nhất ba phép phản xạ;
- viết một phép đẳng cự dưới dạng $x \mapsto Ax + b$, và quyết định từ $A$ và $b$ xem nó là một phép tịnh tiến, một phép quay, một phép phản xạ hay một phép đối xứng trượt;
- tính các tích và các liên hợp của các phép quay, phép phản xạ và phép tịnh tiến;
- chứng minh rằng mỗi nhóm hữu hạn các phép đẳng cự của mặt phẳng là cyclic hoặc nhị diện;
- tìm điểm bất động của một phép đồng dạng, và viết các phép đồng dạng bằng số phức.

## Kiến thức cần có

Từ A1 bạn cần [[dot-product|tích vô hướng]], [[orthogonal-matrix|ma trận trực giao]] và [[determinant|định thức]] của một ma trận $2 \times 2$. Từ A3 bạn cần nhóm và nhóm con, [[dihedral-group|các nhóm nhị diện]] (@def:grp-dihedral), [[conjugacy-class|các lớp liên hợp]] và [[semidirect-product|tích nửa trực tiếp]] (@def:sdp-semidirect). Từ hình học phổ thông bạn cần các phép trượt, lật và xoay, và số phức dưới dạng $re^{i\theta}$. Không cần Chương 1: ở đây mặt phẳng là $\mathbb{R}^2$ với khoảng cách thông thường.
