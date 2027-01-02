---
title: "Các nhóm đồng luân bậc cao"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/index.md
source_hash: "9f8e25d1"
translator: agent
reviewed_by: ""
---

Nhóm cơ bản ghi lại các vòng trong một không gian, sai khác một phép biến dạng. Một vòng là một ánh xạ từ đường tròn $S^1$. Chương này đặt mặt cầu $S^n$ vào chỗ của đường tròn. Các ánh xạ bảo toàn điểm gốc $S^n \to X$, sai khác một đồng luân bảo toàn điểm gốc, lập thành một nhóm $\pi_n(X, x_0)$, và với $n \ge 2$ nhóm này là nhóm abel. Các nhóm này thấy những điều mà đồng điều không thấy. Ánh xạ Hopf $\eta \colon S^3 \to S^2$ bằng không trên mọi nhóm đồng điều rút gọn, nhưng nó không đồng luân với một ánh xạ hằng, nên nó cho một phần tử khác không của $\pi_3(S^2)$. Các thớ của nó là những đường tròn. @fig:hhgp-opening-fibres vẽ hai thớ, và hai đường tròn này móc vào nhau.

::: figure fig:hhgp-opening-fibres {fig=g10-hhgp-hopf-fibres width=0.8}
Hai thớ của ánh xạ Hopf $\eta$, vẽ trong $\mathbb{R}^3$ bằng phép chiếu nổi từ điểm $(0, -i)$ của $S^3$ (@eq:hhgp-stereo). Thớ trên $[1 : 0]$ là đường tròn đơn vị trong mặt phẳng nằm ngang. Thớ trên $[1 : 1]$ là một đường tròn nghiêng. Tại mỗi chỗ cắt, một khe hở đánh dấu sợi nằm phía sau, và hai đường tròn móc vào nhau một lần.
:::

Mục 1.1 nêu câu hỏi này với ánh xạ Hopf. Mục 1.2 định nghĩa các nhóm bằng các ánh xạ từ hình lập phương và chứng minh các luật nhóm. Mục 1.3 dời điểm gốc dọc một đường và cho tác động của $\pi_1$ lên $\pi_n$. Mục 1.4 tính các nhóm của các tích và của các không gian phủ, và nhờ đó tính $\pi_n(S^1)$, $\pi_n(T^2)$ và $\pi_n(\mathbb{R}P^m)$ với $n \ge 2$. Mục 1.5 dựng các nhóm tương đối và dãy khớp dài của một cặp. Mục 1.6 liên hệ các nhóm của $X$ với các nhóm của không gian vòng của nó và của phép treo rút gọn của nó. Mục 1.7 bàn về các H-không gian, và Mục 1.8 dựng tích Whitehead và dùng bất biến Hopf để chỉ ra rằng $\pi_{2n-1}(S^n)$ là vô hạn với $n$ chẵn. Mục 1.9 tính bậc và số móc nối bằng một chương trình Go ngắn.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa $\pi_n(X, x_0)$ bằng các ánh xạ từ hình lập phương và bằng các ánh xạ bảo toàn điểm gốc từ mặt cầu, và chứng minh rằng nó là một nhóm, là nhóm abel với $n \ge 2$;
- dời điểm gốc dọc một đường, tính tác động của $\pi_1$ lên $\pi_n$, và liên hệ các lớp đồng luân bảo toàn điểm gốc với các lớp đồng luân tự do;
- tính $\pi_n$ của các tích và của các không gian phủ, và dùng dãy khớp dài của một cặp;
- chuyển qua lại giữa $\pi_{n+1}(X)$ và $\pi_n(\Omega X)$, và dùng các H-không gian và lập luận Eckmann-Hilton;
- dựng tích Whitehead, tính bất biến Hopf của $[\iota_n, \iota_n]$ và của các ánh xạ $(z, w) \mapsto [z^a : w^b]$, và tìm một hạng tử trực tiếp $\mathbb{Z}$ của $\pi_{2n-1}(S^n)$ với $n$ chẵn;
- tính bậc của một ánh xạ đơn hình giữa các mặt cầu và số móc nối của hai đường cong đóng bằng gói Go `degrees`.

## Kiến thức cần có

Từ G5 bạn cần [[fundamental-group|nhóm cơ bản]] cùng với phép đổi điểm gốc (@thm:fgrp-group, @thm:fgrp-basepoint, @prop:fgrp-path-laws), [[covering-space|các không gian phủ]] và phép nâng các đồng luân (@thm:covr-homotopy-lifting, @cor:covr-simply-connected-lift), và [[cw-complex|các phức CW]] cùng với [[homotopy-extension-property|tính chất mở rộng đồng luân]] (@thm:cw-hep, @prop:cw-quotient-contractible). Bạn cũng cần xấp xỉ tế bào cho các mặt cầu (@cor:cell-spheres-homotopy) và [[sphere-map-degree|bậc]] của một ánh xạ giữa các mặt cầu (@def:cell-degree, @thm:cell-degree-properties). Bạn cần dãy khớp dài và định lý cắt bỏ trong đồng điều (@thm:exc-long-exact, @thm:exc-excision), và [[cup-product|tích cup]] cùng với [[hopf-invariant|bất biến Hopf]] (@thm:cup-commutative, @thm:cup-kunneth, @def:cup-hopf-invariant, @thm:cup-hopf-map). Từ G1 bạn cần [[quotient-topology|các không gian thương]] (@thm:spq-quotient-universal), bổ đề dán (@thm:tmap-pasting), và [[compact-open-topology|tôpô compact-mở]] cùng với luật mũ (@def:fsp-compact-open, @thm:fsp-exponential-law, @thm:fsp-evaluation).
