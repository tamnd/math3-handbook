---
title: "Sự so sánh các vectơ Gauss: Slepian, Sudakov-Fernique và Gordon"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/index.md
source_hash: "65e104e8"
translator: agent
reviewed_by: ""
---

Một tập hữu hạn $T$ gồm các điểm của $\mathbb{R}^n$ và một vectơ Gauss $g$ cho ta các biến ngẫu nhiên $\langle g, t \rangle$ với $t \in T$. Kỳ vọng của biến lớn nhất trong số đó lớn đến mức nào? Với hầu hết các tập, không có công thức cho số này. Nhưng ta có thể so sánh hai tập với nhau.

@fig:gcp-opening cho thấy hai tập, mỗi tập gồm ba điểm, với cùng một vectơ $g$.

::: figure fig:gcp-opening {fig=p8-gcp-opening width=0.95 panels=2}
Hai tam giác đều và một vectơ Gauss $g$, được vẽ bằng một mũi tên xuất phát từ tâm $0$ của tam giác. Số $\langle g, t_i \rangle$ bằng $\lvert g \rvert$ nhân với tọa độ của chân đường vuông góc hạ từ $t_i$ xuống đường thẳng chứa $g$. Kỳ vọng của số lớn nhất là $0.48$ với tam giác trong (a) và $1.20$ với tam giác trong (b).
:::

Nếu các điểm rời xa nhau hơn thì kỳ vọng của biến lớn nhất tăng. Chứng minh nối hai họ biến bằng một đường gồm các vectơ Gauss, rồi tìm dấu của một đạo hàm. Kết quả này cho các cận với hằng số $1$ cho ma trận ngẫu nhiên. Kết quả này cũng dẫn đến độ rộng Gauss, một cách đo độ lớn của một tập. Với xác suất cao, một không gian con ngẫu nhiên có số chiều nhỏ không cắt một tập có độ rộng nhỏ.

## Mục tiêu

Sau chương này bạn có thể:

- viết một họ Gauss hữu hạn thành một tập điểm với mêtric chính tắc của họ đó;
- so sánh các vectơ Gauss bằng phép nội suy và tích phân từng phần;
- dùng các bất đẳng thức Slepian, Sudakov-Fernique và Gordon;
- chặn các giá trị kỳ dị lớn nhất và nhỏ nhất của một ma trận Gauss với hằng số $1$;
- chặn dưới một cận trên đúng bằng một số phủ;
- dùng độ rộng Gauss để chứng tỏ rằng một không gian con ngẫu nhiên không cắt một tập cho trước;
- ước lượng độ rộng của một tập hữu hạn, kèm theo một cận sai số.

## Kiến thức cần có

Chương 1: @prop:sgv-maximum, @prop:sgv-gaussian-maximum. Chương 2: @eq:rvd-mean-length. Chương 5: @thm:lsi-herbst, @thm:lsi-poincare. Chương 6: @eq:rmn-extreme, @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume. P3: @def:lind-gaussian-vector, @prop:lind-gaussian-linear, @def:brown-gaussian-process. A1 và A2: @lem:weyl-singular, @thm:spec-square-root. N1: @thm:mean-value. N6: @thm:mct-dominated, @thm:mct-monotone, @thm:mct-parameter-derivative, @thm:fub-fubini, @prop:fub-layer-cake, @thm:lsp-riesz-fischer. N7: @thm:hahn-norming.

Trong chương này, $T$ là một tập và $t$ là một điểm của $T$. Tham số của một đường là $u$, còn $\tau$ là một mức của một biến ngẫu nhiên. Các vectơ $g$ và $h$ là vectơ Gauss chuẩn tắc, và $\lVert X \rVert_{L^2} = (\mathbb{E} X^2)^{1/2}$. Ta viết $a_k$ cho kỳ vọng của độ dài của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$. Các chữ $C$ và $c$ chỉ các hằng số tuyệt đối dương.

Các chương trình nằm trong `examples/P8/comparison/`.
