---
title: "Ghi chú"
source: content/T8-diophantine-approximation/03-liouville-e-pi/notes.md
source_hash: "351be009"
translator: agent
reviewed_by: ""
---

## Lịch sử

Liouville công bố các số của ông vào năm 1844 [@liouville1844]. Hermite chứng minh định lý về $e$ vào năm 1873 [@hermite1873], và Lindemann chứng minh định lý về $\pi$ vào năm 1882 [@lindemann1882]. Erdős viết về tổng và tích của các số Liouville vào năm 1962 [@erdos1962c].

Năm 1978, Apéry thông báo rằng $\zeta(3)$ vô tỉ, và bài báo của ông ra năm 1979 [@apery1979]. Beukers công bố các tích phân cho $\zeta(2)$ và $\zeta(3)$ vào năm 1979 [@beukers1979]. Cận của Chebyshev cho hàm $\psi$ có từ năm 1852 [@chebyshev1852]. Cận đầu tiên cho $\mu(\pi)$, của Mahler, là $42$ [@mahler1953]. Phần mở đầu của [@zeilbergerzudilin2020] nêu tên các tác giả của những cận nằm giữa nó và $7.1033$.

Các lớp của Mahler có từ năm 1932 [@mahler1932]. Bài báo của Popken về $e$ có trước đó [@popken1929]. Phần mở đầu của [@ooto2019] tập hợp các sự kiện chính về các lớp này.

## Đi tiếp từ đây

Chương 4 chứng minh định lý Lindemann-Weierstrass cho các số mũ đại số tùy ý. Các Chương 5 đến 9 cần các hàm phụ trợ mà không ai viết ra được. Tích phân cho $\zeta(3)$ thuộc về T22, và N8 có những con đường khác đến $\zeta(2)$.

Trong Mathlib [@mathlib2026], vị từ là `Liouville`, với định lý `Liouville.transcendental`. Hai nửa của @thm:dliu-residual-null là `eventually_residual_liouville` và `volume_setOfPred_liouville`. Phần giải tích của chứng minh của Hermite là `LindemannWeierstrass.exp_polynomial_approx`. Với $\pi$, có `irrational_pi`. Các tên này lấy từ phiên bản mà quyển sách này dùng. Phiên bản ngày 24 tháng 12 năm 2026 còn có `transcendental_e` và `Real.transcendental_pi`.

## Sách khác

Tài liệu [@baker1975b, Chapter 1] trình bày khởi nguồn của lý thuyết trong tám trang. Tài liệu [@bugeaud2004, Chapter 1] nói về phép xấp xỉ bằng các số hữu tỉ, và Chương 3 của sách đó nói về các lớp của Mahler và của Koksma.
