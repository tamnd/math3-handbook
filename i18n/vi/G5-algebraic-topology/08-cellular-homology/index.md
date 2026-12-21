---
title: "Đồng điều tế bào và đặc trưng Euler"
source: content/G5-algebraic-topology/08-cellular-homology/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Khối hai mươi mặt có $12$ đỉnh, $30$ cạnh và $20$ tam giác, và $12 - 30 + 20 = 2$. Mặt cầu cũng có thể được dựng từ một điểm và một đĩa mà toàn bộ biên được dán vào điểm đó, và $1 - 0 + 1 = 2$ (@fig:cell-opening). Hai phép đếm cho cùng một kết quả, và chương này giải thích vì sao. Mỗi ô của một phức CW cho một phần tử sinh của một phức xích. Đồng điều của phức nhỏ này là đồng điều kỳ dị của không gian, nên phép đếm đan dấu các ô chỉ phụ thuộc vào không gian.

::: figure fig:cell-opening {fig=g5-cell-opening width=0.8}
Hai cấu trúc ô trên mặt cầu. (a) Khối hai mươi mặt, với $12$ đỉnh, $30$ cạnh và $20$ tam giác; phép chiếu xuyên tâm của nó lên mặt cầu là một phức CW. (b) Một ô $0$ chiều $v$ và một ô $2$ chiều, một đĩa mà toàn bộ biên đi tới $v$. Cả hai cho phép đếm đan dấu bằng $2$, tức tổng đan dấu $1 - 0 + 1$ của các số Betti của $S^2$.
:::

Đồng điều kỳ dị được định nghĩa cho mọi không gian, nhưng các nhóm xích của nó là tự do trên mọi ánh xạ $\Delta^n \to X$, quá nhiều để tính toán. Đồng điều đơn hình là hữu hạn, nhưng một phép tam giác phân của $\mathbb{R}P^3$ hay của một mặt có giống $2$ cần rất nhiều đơn hình. Đồng điều tế bào giữ lại tính hữu hạn và bỏ đi các đơn hình. Không gian xạ ảnh $\mathbb{R}P^n$ có một ô trong mỗi số chiều, và đồng điều của nó đến từ $n$ số nguyên $0$ và $2$.

Biên của một ô là một ánh xạ từ một mặt cầu, và các số nguyên trong biên tế bào là bậc của các ánh xạ $S^{k-1} \to S^{k-1}$. Mục 8.1 so sánh hai cấu trúc ô của mặt cầu. Mục 8.2 định nghĩa bậc bằng phần tử sinh của $H_n(S^n)$ từ Chương 7, và chứng minh rằng mặt cầu $S^n$ có một trường tiếp xúc không có không điểm chỉ khi $n$ lẻ. Mục 8.3 dựng phức xích tế bào, chứng minh rằng đồng điều của nó là đồng điều kỳ dị, và tính biên của nó bằng bậc. Mục 8.4 tính đồng điều của các không gian xạ ảnh, các không gian thấu kính, các mặt ứng với các từ của Chương 3 và các tích của mặt cầu. Mục 8.5 chứng minh rằng đặc trưng Euler của một phức CW hữu hạn là tổng đan dấu của các số Betti của nó. Mục 8.6 phát biểu định lý xấp xỉ tế bào, và Mục 8.7 liên kết chương với định lý Gauss-Bonnet và chỉ số của trường vectơ trong G3.

## Mục tiêu

Sau chương này, bạn có thể:

- tính bậc của một ánh xạ $S^n \to S^n$ từ các bậc địa phương, và dùng nó cho các phép đối xứng qua siêu phẳng, ánh xạ xuyên tâm đối và các ánh xạ không có điểm bất động;
- xác định với những $n$ nào thì mặt cầu $S^n$ có một trường tiếp xúc không có không điểm;
- dựng phức xích tế bào của một phức CW và tính biên của nó từ bậc của các ánh xạ dán;
- tính đồng điều của $\mathbb{R}P^n$, $\mathbb{C}P^n$, các không gian thấu kính, các mặt $M_g$ và $N_h$, $S^n \times S^m$ và mặt xuyến $T^n$, bằng tay và bằng gói Go `cellular`;
- chứng minh rằng đặc trưng Euler của một phức CW hữu hạn chỉ phụ thuộc vào kiểu đồng luân của nó, và dùng nó cho các khối đa diện và các không gian phủ;
- phát biểu định lý xấp xỉ tế bào và dùng nó để chứng tỏ rằng các ánh xạ $S^k \to S^n$ với $k < n$ đồng luân với ánh xạ hằng.

## Kiến thức cần có

Từ Chương 7 bạn cần dãy khớp dài của một cặp và của một bộ ba (@thm:exc-long-exact, @prop:exc-pair-sequence), định lý cắt bỏ và các cặp tốt (@thm:exc-excision, @prop:exc-good-pair-quotient), đồng điều của các mặt cầu (@thm:exc-spheres) và phép treo (@prop:exc-suspension). Từ Chương 6 bạn cần dạng chuẩn Smith của một ma trận biên (@thm:shom-snf-homology), tính bất biến đồng luân (@thm:shom-homotopy-invariance), các số Betti (@def:shom-betti) và định lý Hurewicz (@thm:shom-hurewicz). Từ Chương 5 bạn cần các phức CW và ánh xạ đặc trưng của chúng (@def:cw-complex, @def:cw-characteristic-map), các ô của không gian xạ ảnh và của không gian thấu kính (@prop:cw-projective, @prop:cw-lens). Bạn cũng cần mặt ứng với một từ (@prop:cw-word-surface) và các tập compact trong một phức (@thm:cw-compact-finite). Từ Chương 2 và Chương 4 bạn cần bậc của một vòng trong đường tròn (@def:fgrp-loop-degree) và tiêu chuẩn nâng (@thm:covr-lifting-criterion). Từ A2 bạn cần hạng và số chiều hạt nhân trong các dãy khớp (@cor:quo-alternating-sum), và từ A3 là công thức chỉ số Schreier (@prop:pres-schreier-index).
