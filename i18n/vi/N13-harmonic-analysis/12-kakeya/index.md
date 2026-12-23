---
title: "Các tập Besicovitch và bài toán Kakeya"
source: content/N13-harmonic-analysis/12-kakeya/index.md
source_hash: "259ae012"
translator: agent
reviewed_by: ""
---

Một cây kim dài $1$ nằm trong mặt phẳng. Nó chuyển động cho đến khi hai đầu của nó đã đổi chỗ cho nhau, nên trên đường đi nó chỉ theo mọi phương. Một miền mà trong đó cây kim làm được điều này có thể có diện tích nhỏ đến mức nào?

Trong @fig:hkk-opening có ba miền. Hình tròn không phải là miền tốt nhất, và tam giác cũng không.

::: figure fig:hkk-opening {fig=n13-hkk-opening width=0.95}
Cây kim đơn vị trong một hình tròn đường kính $1$, trong một tam giác đều có chiều cao $1$ và trong miền nằm bên trong một đường deltoid. Các diện tích là $\frac\pi4 = 0.785$, $\frac{1}{\sqrt3} = 0.577$ và $\frac\pi8 = 0.393$.
:::

Câu trả lời là diện tích có thể nhỏ tùy ý. Thậm chí có một tập có diện tích $0$ chứa một đoạn thẳng đơn vị theo mọi phương. Các tập như vậy không chỉ là một điều lạ. Chúng cho thấy rằng phép cắt sắc các tần số theo một hình tròn là một toán tử không bị chặn trên $L^p$ với mỗi $p \ne 2$. Điều này kết thúc câu hỏi của Chương 6 về hàm chỉ thị của một hình tròn. Trong số chiều cao hơn, câu hỏi các tập như vậy có thể nhỏ đến mức nào dẫn đến những bài toán mở.

## Mục tiêu

Sau chương này bạn có thể:

- trượt các tam giác mỏng chồng lên nhau để hợp của chúng có diện tích nhỏ;
- dựng một tập có độ đo $0$ chứa một đoạn thẳng đơn vị theo mọi phương, và quay một cây kim trong một diện tích nhỏ;
- chứng minh rằng các trung bình trên những hình chữ nhật mỏng theo mọi phương không kiểm soát được một hàm;
- chặn hàm cực đại Kakeya trong mặt phẳng, và suy ra rằng một tập Besicovitch trong mặt phẳng có số chiều $2$;
- chứng minh định lý của Fefferman nói rằng hình cầu không phải là một nhân tử;
- tìm các cận dưới cho số chiều trong $\mathbb{R}^n$, và nói được điều gì đã biết và điều gì còn mở.

## Kiến thức cần có

Bạn cần độ đo Hausdorff và số chiều Hausdorff từ N6 (@def:haus-dimension, @prop:haus-countable-stability) và số chiều đếm hộp (@def:haus-box-dimension). Từ sách này bạn cần các hàm cực đại của Chương 1, các nhân tử (@def:hml-lp-multiplier, @prop:hml-rules), biến đổi Hilbert (@ex:hht-half-line), và các danh sách hàm (@thm:hlp-khinchin, @prop:hlp-marcinkiewicz-zygmund). Mục 12.8 còn dùng toán tử thác triển của Chương 11.

Độ đo của một tập $E \subseteq \mathbb{R}^n$ là $|E|$, và với $n = 2$ ta gọi nó là diện tích. Độ đo mặt của mặt cầu đơn vị $S^{n-1}$ là $\sigma$. Một hướng là một vectơ đơn vị $e \in S^{n-1}$, và một đoạn thẳng đơn vị theo hướng $e$ là một tập $\{a + te : 0 \le t \le 1\}$. Hai hướng ngược nhau cho cùng một phương. Hàm chỉ thị của $E$ là $1_E$. Các hằng số $c > 0$ và $C$ có thể thay đổi từ dòng này sang dòng khác. Chúng phụ thuộc nhiều nhất vào $n$ và $p$, trừ khi ta nói thêm.
