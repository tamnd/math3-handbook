---
title: "Phép chiếu ngẫu nhiên và bổ đề Johnson-Lindenstrauss"
source: content/C5-data-analysis/10-random-projections/index.md
source_hash: "abee984d"
translator: agent
reviewed_by: ""
---

@fig:jll-opening lấy 1797 chữ số viết tay của Chương 1 dưới dạng ảnh bitmap 32 nhân 32 điểm ảnh, tức là các điểm của $\mathbb{R}^{1024}$ [@alpaydin1998]. Một ma trận gồm các số ngẫu nhiên có phân phối chuẩn ánh xạ chúng vào $\mathbb{R}^k$, với $k$ nhỏ hơn nhiều so với 1024.

::: figure fig:jll-opening {fig=c5-jll-opening width=0.95}
1797 ảnh bitmap như các điểm của $\mathbb{R}^{1024}$, được ánh xạ vào $\mathbb{R}^k$ bởi $x \mapsto Gx/\sqrt{k}$ với một ma trận $G$ gồm các số chuẩn tắc độc lập (hạt giống 10). Mỗi ô là một biểu đồ tần suất của tỉ số giữa bình phương khoảng cách sau phép ánh xạ và bình phương khoảng cách trước đó, với 2000 cặp ảnh bitmap ngẫu nhiên (hạt giống 12). Từ trái sang phải, $k = 10$, $40$ và $160$. Các tỉ số có độ lệch chuẩn 0.399, 0.218 và 0.119, gần với $\sqrt{2/k} = 0.447$, $0.224$ và $0.112$.
:::

Phép ánh xạ không hề nhìn vào dữ liệu, vậy mà các tỉ số vẫn tụ lại quanh 1, và tụ gần hơn khi $k$ tăng. Với $k = 160$, cả 2000 tỉ số đều nằm giữa 0.673 và 1.515.

Chương này giải thích vì sao, bằng bổ đề của Johnson và Lindenstrauss. Một phép ánh xạ ngẫu nhiên vào $O(\varepsilon^{-2} \log n)$ chiều giữ mọi bình phương khoảng cách của $n$ điểm trong phạm vi các thừa số $1 \pm \varepsilon$, bất kể số chiều $d$ là bao nhiêu. Cùng lập luận đó cho phép giải bình phương tối thiểu trên một bản phác thảo, và giải thích SVD ngẫu nhiên của C3.

Các chương trình nằm trong `examples/C5/sketch/`.

## Mục tiêu

Sau chương này, bạn có thể:

- chiếu dữ liệu bằng ma trận Gauss và ma trận dấu, và đo độ méo của mọi khoảng cách giữa từng cặp;
- định nghĩa biến ngẫu nhiên dưới Gauss, và chứng minh cận đuôi của chúng cùng cận cho các tổng có trọng số của chúng;
- chứng minh cận đuôi của trung bình khi bình phương và bổ đề Johnson-Lindenstrauss, và tính số hàng mà bổ đề cần;
- dựng một lưới của mặt cầu, và chứng minh rằng $O(d/\varepsilon^2)$ hàng ngẫu nhiên nhúng được một không gian con có số chiều $d$;
- giải bình phương tối thiểu trên một bản phác thảo, và chặn phần dư của nó;
- đọc SVD ngẫu nhiên của C3 như một phép chiếu ngẫu nhiên, và so sánh phép chiếu ngẫu nhiên với các thành phần chính cho bài toán láng giềng gần nhất.

## Kiến thức cần có

Từ P1, bạn cần [[moment-generating-function|hàm sinh mômen]] (@def:mgf, @prop:mgf-normal, @thm:mgf-sum-independent), bất đẳng thức Markov và cận Chernoff (@thm:markov-inequality, @thm:chernoff-bound), cận hợp (@thm:union-bound), cùng bổ đề Hoeffding và bất đẳng thức Hoeffding (@lem:lln-hoeffding-lemma, @thm:hoeffding). Bạn cũng cần [[standard-normal-distribution|phân phối chuẩn tắc]] và các ánh xạ affine của nó (@thm:normal-affine). Từ P2, bạn cần [[chi-squared-distribution|phân phối khi bình phương]] và hàm sinh mômen của nó (@prop:sdist-chi-squared-mgf). Từ N3, bạn cần [[epsilon-net|lưới]] (@def:cpt-epsilon-net). Từ A1, bạn cần [[least-squares-solution|bình phương tối thiểu]] (@thm:normal-equations, @thm:least-squares-qr), [[singular-value|giá trị kỳ dị]], định lý Rayleigh (@thm:rayleigh) và [[condition-number|số điều kiện]] (@def:condition-number). Từ C1, bạn cần [[preconditioner|bộ tiền điều kiện]] (@def:itm-preconditioner), và từ C3 là [[randomized-svd|SVD ngẫu nhiên]] (@alg:svdc-randomized, @prop:svdc-randomized). Từ Chương 1 của tập này, bạn cần bình phương khoảng cách và ma trận Gram (@def:dmx-gram, @thm:dmx-gram-distance), và từ Chương 3 là [[principal-score|điểm thành phần chính]] và xấp xỉ hạng thấp tốt nhất (@def:eym-scores, @thm:eym-mirsky-approximation).
