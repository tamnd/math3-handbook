---
title: "Tương ứng RSK"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/index.md
source_hash: "398ebd2d"
translator: agent
reviewed_by: ""
---

Một hoán vị của $n$ chữ và một cặp bảng Young chuẩn cùng hình dạng có $n$ ô trông như hai thứ khác nhau. Có $n!$ hoán vị, và Chương 1 đã chứng minh bằng các toán tử lên và xuống rằng cũng có $n!$ cặp như vậy (@cor:ptab-sum-squares). Chương này cho một song ánh giữa hai tập đó. Song ánh đặt lần lượt từng chữ của hoán vị vào một bảng Young theo một quy tắc đơn giản. Một bảng Young thứ hai ghi lại chỗ mà bảng thứ nhất lớn thêm. Cùng quy tắc đó áp dụng được cho các từ và cho các ma trận có các phần tử trong $\mathbb{N}$. Sau đó song ánh chứng minh đẳng thức Cauchy mà không cần tính toán đại số, và các bảng của nó đo các dãy con tăng dài nhất của từ. @fig:rskc-pairs cho sáu hoán vị của ba chữ cùng với các cặp của chúng.

::: figure fig:rskc-pairs {fig=d6-rskc-pairs width=0.97}
Sáu hoán vị $w$ của $1, 2, 3$, mỗi hoán vị kèm cặp bảng Young chuẩn $P$ và $Q$ của nó. Sáu cặp đôi một khác nhau, và chúng là tất cả các cặp bảng Young chuẩn cùng hình dạng có ba ô. Cặp có $P = Q$ khi và chỉ khi hoán vị là một trong bốn hoán vị $123$, $132$, $213$ và $321$, tức là các phép đối hợp.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chèn một chữ vào một bảng Young nửa chuẩn, đảo ngược phép chèn, và tính cặp $(P(w), Q(w))$ của một từ;
- chuyển qua lại giữa một ma trận có các phần tử trong $\mathbb{N}$, bảng hai dòng của nó và cặp bảng Young của nó, và chứng minh cả hai đẳng thức Cauchy bằng các song ánh này;
- tính cặp của một hoán vị bằng một sơ đồ tăng trưởng, và chứng minh rằng hoán vị nghịch đảo đổi chỗ $P$ và $Q$;
- đọc ra các dãy con tăng dài nhất và giảm dài nhất của một từ, và các hợp của chúng, từ hình dạng của $P(w)$;
- đếm các hoán vị không có dãy con tăng dài bằng một định thức của các hàm Bessel.

## Kiến thức cần có

Từ Chương 1, bạn cần [[young-lattice|dàn Young]] (@def:ptab-young-lattice, @prop:ptab-chains), các [[horizontal-strip|dải ngang]] (@def:ptab-skew-diagram, @lem:ptab-strips) và phép đếm các phép đối hợp bằng bảng Young (@thm:ptab-involutions). Từ Chương 2, bạn cần phép đặc biệt hóa mũ (@def:symf-ex, @prop:symf-exponential). Từ Chương 4, bạn cần các [[schur-function|hàm Schur]] (@def:schf-schur), đẳng thức Cauchy (@thm:schf-cauchy), đẳng thức Cauchy đối ngẫu (@eq:schf-dual-cauchy) và công thức của Jacobi và Trudi (@thm:schf-jacobi-trudi). Từ Chương 5, bạn cần các điểm giảm của một bảng Young chuẩn (@def:qsym-tableau-descent) và khai triển của một hàm Schur theo các hàm tựa đối xứng cơ bản (@thm:qsym-schur). Từ D2, bạn cần các [[semistandard-tableau|bảng Young nửa chuẩn]] (@def:lgv-semistandard-tableau), các [[descent-of-permutation|tập điểm giảm]] và chỉ số chính (@def:pst-descent, @def:pst-major-index). Từ D1, bạn cần định lý của Erdős và Szekeres (@thm:erdos-szekeres) và thuật toán sắp xếp patience (@alg:patience-sorting). Từ A8, bạn cần các [[standard-young-tableau|bảng Young chuẩn]] (@def:ytab-standard) và công thức độ dài móc (@thm:ytab-hook-length). Từ A2, bạn cần công thức của Cauchy và Binet (@cor:wedge-cauchy-binet).
