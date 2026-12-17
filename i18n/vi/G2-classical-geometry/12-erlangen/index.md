---
title: Chương trình Erlangen của Klein và định lý ba phép phản xạ
source: content/G2-classical-geometry/12-erlangen/index.md
source_hash: "13890a88"
translator: agent
reviewed_by: ""
---

Tập sách này đã nghiên cứu mặt phẳng Euclid (Chương 2), mặt phẳng afin (Chương 5), mặt phẳng xạ ảnh (Chương 8 và 9), mặt cầu (Chương 7) và mặt phẳng hyperbolic (Chương 10). Mỗi mặt phẳng đi kèm với nhóm chuyển động riêng của nó. @fig:erl-opening di chuyển một tam giác bằng ba trong số các nhóm này. Nhóm Euclid giữ các cạnh của nó, nhóm afin chỉ giữ các tỉ số trên mỗi cạnh, và nhóm xạ ảnh chỉ giữ các đường thẳng.

::: figure fig:erl-opening {fig=g2-erl-opening width=0.9}
Một tam giác $T$ và các ảnh của nó qua ba nhóm. Trái: các chuyển động Euclid giữ độ dài và góc. Giữa: các ánh xạ afin giữ các đường thẳng song song và trung điểm của các cạnh. Phải: các ánh xạ xạ ảnh giữ các đường thẳng, nhưng một trung điểm có thể rời khỏi vị trí chính giữa.
:::

Năm 1872 Felix Klein đề nghị định nghĩa một hình học qua nhóm của nó. Một tính chất là hình học khi nhóm giữ nó, và hai hình học so sánh với nhau như các nhóm của chúng so sánh với nhau. Chương này làm chính xác ý tưởng đó và dùng nó theo ba cách. Thứ nhất, một định lý chứng minh cho một nhóm lớn hơn thì đúng cho mỗi nhóm nhỏ hơn, và một chứng minh có thể đưa hình về một vị trí đơn giản trước khi bắt đầu. Thứ hai, mặt phẳng hyperbolic và mặt phẳng eliptic đều sống trong mặt phẳng xạ ảnh: mỗi mặt phẳng là hình học của các ánh xạ xạ ảnh giữ một cônic, và khoảng cách đến từ một tỉ số kép. Thứ ba, một chứng minh duy nhất của định lý ba phép phản xạ đúng trên mặt cầu, trong mặt phẳng hyperbolic và, qua bản đồ afin, trong mặt phẳng Euclid. Nó mở rộng thành định lý Cartan-Dieudonné trong mọi số chiều.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả một hình học như một tập cùng với một nhóm, và tìm các bất biến của một nhóm;
- đặt các nhóm Euclid, đồng dạng, afin và xạ ảnh vào một dãy, và chuyển một chứng minh xuống theo dãy;
- đồng nhất một không gian thuần nhất $X$ với $G / G_x$, cho $\mathrm{E}^2$, $S^2$ và $\mathbf{H}^2$;
- tính khoảng cách trong mô hình Klein bằng một nửa logarit của một tỉ số kép, và giải thích vì sao mặt phẳng eliptic và mặt phẳng Euclid khớp với cùng sơ đồ đó;
- chứng minh rằng mỗi phần tử của $\mathrm{O}(B)$, với một dạng $B$ có ký số $(3, 0)$ hoặc $(2, 1)$, là tích của nhiều nhất ba phép phản xạ của $B$, và chứng minh định lý Cartan-Dieudonné;
- viết một chương trình phân tích một phép đẳng cự của $\mathrm{E}^2$, $S^2$ hoặc $\mathbf{H}^2$ thành các phép phản xạ.

## Kiến thức cần có

Từ A3 bạn cần tác động nhóm, quỹ đạo và nhóm con ổn định (@def:act-action, @def:act-stabilizer, @thm:act-orbit-stabilizer). Từ A2 bạn cần các dạng song tuyến tính đối xứng và luật Sylvester (@def:form-bilinear, @def:form-nondegenerate, @thm:form-sylvester). Chương này dùng phần lớn tập sách: các phép đẳng cự của mặt phẳng từ Chương 2 (@thm:ipl-three-reflections), nhóm afin từ Chương 5 (@def:afg-affine-group) và mặt cầu từ Chương 7 (@thm:sph-three-reflections). Nó cũng dùng các ánh xạ xạ ảnh và tỉ số kép từ Chương 9 (@def:pmap-cross-ratio), và mô hình hyperboloid từ Chương 10 (@thm:hyb-three-reflections). Chương 11 chỉ được dùng trong các nhận xét.
