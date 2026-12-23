---
title: "Mặt Riemann và ánh xạ chỉnh hình"
source: content/G6-riemann-surfaces/01-riemann-surfaces/index.md
source_hash: "d2df13bb"
translator: agent
reviewed_by: ""
---

Hàm $\sqrt{z}$ có hai giá trị tại mỗi điểm $z \neq 0$, còn $\log z$ có vô số giá trị. Câu trả lời của Riemann là trải hàm đó lên một mặt nằm phía trên mặt phẳng, với một điểm cho mỗi giá trị. Trên mặt đó hàm có một giá trị tại mỗi điểm. @fig:rsurf-opening vẽ mặt của $\sqrt{z}$: hai bản sao của mặt phẳng, cắt dọc theo nửa trục thực dương rồi dán chéo nhau. Chương này biến các mặt như vậy thành những không gian tự thân, các mặt Riemann, và nghiên cứu các ánh xạ chỉnh hình giữa chúng.

::: figure fig:rsurf-opening {fig=g6-rsurf-opening width=0.7}
Mặt của $\sqrt{z}$ trên đĩa $|z| < 1$. Hai lá được cắt dọc theo đoạn $[0, 1)$. Bờ trên của vết cắt trên mỗi lá được dán với bờ dưới trên lá kia, nên một vòng quanh $0$ một lần đi từ lá này sang lá kia. Độ cao của một điểm là $\operatorname{Im} \sqrt{z}$, có dấu ngược nhau trên hai lá. Độ cao đó bằng $0$ phía trên vết cắt, nơi hình vẽ trong không gian buộc phải để hai lá cắt nhau.
:::

Mục 1.1 dựng các mặt của $\sqrt{z}$ và $\log z$ từ thác triển giải tích của N5. Mục 1.2 định nghĩa mặt Riemann bằng các bản đồ có ánh xạ chuyển chỉnh hình. Mục 1.3 cho các ví dụ đầu tiên: các tập mở của $\mathbb{C}$, mặt cầu Riemann $\mathbb{P}^1$ và các hình xuyến $\mathbb{C}/\Lambda$. Các Mục 1.4 và 1.5 chuyển lý thuyết hàm và ánh xạ chỉnh hình của N5 sang mặt Riemann, từ định lý đồng nhất đến dạng địa phương $z \mapsto z^k$. Các Mục 1.6 và 1.7 dựng mặt Riemann từ các đường cong phẳng, afin và xạ ảnh. Mục 1.8 định nghĩa giống của một mặt Riemann compact, và Mục 1.9 gặp các mặt của G3.

## Mục tiêu

Sau chương này bạn có thể:

- dựng một mặt Riemann từ một tập bản đồ phức, và kiểm tra rằng một không gian cho trước cùng các bản đồ là một mặt Riemann;
- chứng minh rằng một mặt Riemann là một mặt trơn định hướng được, và rằng một hàm chỉnh hình trên một mặt Riemann compact là hằng;
- tính cấp của một hàm phân hình tại mỗi điểm của $\mathbb{P}^1$, kể cả $\infty$, và dùng dạng địa phương $z \mapsto z^k$ của một ánh xạ chỉnh hình;
- tìm các tự đẳng cấu của $\mathbb{C}$ và của $\mathbb{P}^1$;
- chứng tỏ một đường cong phẳng là trơn, viết các bản đồ của nó, và theo dõi các giá trị của $y$ dọc một đường trong mặt phẳng $x$, bằng tay và bằng gói Go `continuation`;
- tìm giống của $\mathbb{P}^1$ và của một hình xuyến từ định lý phân loại mặt.

## Kiến thức cần có

Từ N5 bạn cần mặt cầu Riemann (@def:hol-riemann-sphere), định lý đồng nhất và nguyên lý môđun cực đại (@thm:cif-identity, @thm:cif-maximum-modulus). Bạn cần các cực điểm, cấp của chúng và điểm ở vô cực (@def:laur-order, @def:laur-meromorphic, @def:laur-infinity, @thm:laur-rational). Bạn cũng cần dạng địa phương của một hàm chỉnh hình (@thm:argp-local-form, @thm:argp-open-mapping) và các ánh xạ Möbius (@thm:conf-mobius-group). Sau cùng là thác triển giải tích (@def:gz-function-element, @thm:gz-monodromy) và các hình xuyến $\mathbb{C}/\Lambda$ (@def:ell-torus). Từ G4 bạn cần tập bản đồ và tập bản đồ tối đại (@def:smf-atlas, @thm:smf-maximal-atlas), định hướng (@def:stk-orientation) và định lý tam giác phân (@thm:pou-triangulation). Từ G5 bạn cần ánh xạ phủ (@def:covr-covering), định lý phân loại mặt (@thm:cw-classification) và đồng điều bậc cao nhất của một đa tạp đóng (@thm:pdual-top-homology). Từ N2 bạn cần định lý hàm ẩn (@thm:implicit-function).
