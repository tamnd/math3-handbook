---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/09-de-moivre/notes.md
source_hash: "674d9824"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các công thức tính $\cos n\theta$ và $\sin n\theta$ có trước khi người ta biểu diễn số phức trên mặt phẳng. Năm 1593, nhà toán học xứ Flanders Adriaan van Roomen, người Leuven, đưa ra một bài toán thách đố: một phương trình bậc 45. François Viète nhận ra rằng phương trình đó có được khi viết $\sin 45\theta$ theo $\sin\theta$, và ông giải nó bằng hệ thức này. Ông công bố lời giải năm 1595 [@oconnor2000a]. @exr:moivre-viete trình bày ý tưởng này cho $\sin 5\theta$.

Abraham de Moivre là một nhà toán học người Pháp sống ở London. Ông đưa ra một công thức gần với công thức này trong một bài báo năm 1707, và công thức của @thm:moivre-formula xuất hiện trong một bài báo năm 1722 [@oconnor2004m]. Ông chưa có hình ảnh của Chương 8: cách nhìn hình học về số phức chỉ ra đời năm 1797.

Leonhard Euler viết $e^{ix} = \cos x + i\sin x$ trong cuốn sách Introductio in analysin infinitorum năm 1748 của ông [@nahin2010].

## Đi tiếp từ đây

Chương 10 giải phương trình $z^n = w$. Công thức De Moivre cho thấy các nghiệm là $n$ điểm trên một đường tròn, nằm ở các đỉnh của một đa giác đều. Chương 11 dùng các lũy thừa $z^n$ trên một đường tròn lớn để chứng minh rằng mọi đa thức đều có nghiệm.

Các tổng của @thm:moivre-cos-sum là những ví dụ đầu tiên của tổng Fourier, cách viết một tín hiệu tuần hoàn thành tổng của các côsin và các sin. Với $e^{i\theta}$, các tổng này trở thành cấp số nhân. Trong giải tích, các công thức của @ex:moivre-cos-cubed giúp tính tích phân của các lũy thừa của $\cos\theta$, và hàm $e^{(a + bi)t}$ với $a < 0$ mô tả một dao động tắt dần.

Trong Mathlib, công thức De Moivre là `Complex.cos_add_sin_mul_I_pow`. Định nghĩa của hàm mũ phức dùng một chuỗi lũy thừa, và `Complex.exp_mul_I` chính là @eq:moivre-euler.

## Sách khác

Needham [@needham2023, Chương 1] dùng $e^{i\theta}$ ngay từ đầu, và giải thích nó bằng vận tốc của @rem:moivre-derivative. Andreescu và Andrica [@andreescu2005] có nhiều bài toán về lũy thừa, góc bội và tổng các côsin. Nahin [@nahin2010] kể lịch sử của công thức De Moivre và công thức Euler, và đưa ra nhiều ứng dụng. Stillwell [@stillwell2010] đặt các công thức này vào lịch sử của đại số và lượng giác.
