---
title: Ghi chú
source: content/N5-complex-analysis/09-conformal/notes.md
source_hash: "db134629"
translator: agent
reviewed_by: ""
---

## Lịch sử

August Ferdinand Möbius nghiên cứu các ánh xạ của mặt phẳng biến đường tròn thành đường tròn trong cuốn Theorie der Kreisverwandtschaft năm 1855 [@mobius1855]. Ông nhận thấy rằng các ánh xạ này đóng kín đối với phép hợp và bảo toàn tỉ số kép của bốn điểm. Bernhard Riemann đưa ánh xạ bảo giác vào giải tích phức trong luận án năm 1851 của mình [@riemann1851]. Ông phát biểu rằng mọi miền đơn liên có nhiều hơn một điểm biên đều tương đương bảo giác với đĩa, định lý của Chapter 10. Chứng minh của ông dùng nguyên lý Dirichlet và về sau cần được sửa chữa.

Elwin Bruno Christoffel [@christoffel1867] và Hermann Amandus Schwarz [@schwarz1869] tìm ra các ánh xạ từ một nửa mặt phẳng lên các đa giác vào khoảng cùng một thời điểm. Schwarz chứng minh bổ đề của @thm:conf-schwarz-lemma cho các ánh xạ đơn ánh như một bước trong công trình của ông về ánh xạ bảo giác. Constantin Carathéodory phát biểu nó ở dạng tổng quát và đặt tên cho nó [@caratheodory1912]. Georg Pick viết nó ở dạng bất biến của @thm:conf-schwarz-pick [@pick1916].

## Đi tiếp từ đây

Chapter 10 chứng minh rằng mọi miền đơn liên khác $\mathbb{C}$ đều tương đương bảo giác với đĩa. Bổ đề Schwarz làm cho ánh xạ là duy nhất khi $f(a) = 0$ và $f'(a) > 0$, và chứng minh sự tồn tại của ánh xạ dùng tính chất cực trị của @thm:conf-schwarz-lemma. Chapter 8 chứng minh nguyên lý phản xạ mà phác thảo chứng minh của @thm:conf-schwarz-christoffel dùng đến, và giải bài toán Dirichlet trên đĩa, bài toán mà @cor:conf-dirichlet-transfer chuyển sang các miền khác. Chapter 13 nghịch đảo tích phân của @eq:conf-rectangle và thu được các hàm eliptic của Jacobi. G2 nghiên cứu mặt phẳng hyperbolic, với đĩa của @def:conf-hyperbolic-distance là một trong các mô hình của nó.

## Sách khác

[@ahlfors1979, Chapter 3] trình bày tính bảo giác, ánh xạ Möbius, tỉ số kép, tính đối xứng và các ánh xạ sơ cấp của chương này, và [@ahlfors1979, Chapter 6] chứng minh công thức Schwarz-Christoffel. [@steinshakarchi2003, Chapter 8] chứng minh bổ đề Schwarz, tìm các tự đẳng cấu của đĩa và nửa mặt phẳng, và tính ánh xạ lên hình chữ nhật. [@needham2023] vẽ hình học của các ánh xạ Möbius, với các kiểu của chúng và mối liên hệ với các phép biến đổi Lorentz của @exr:conf-lorentz. Cuốn sách của Tobin Driscoll và Lloyd Trefethen [@driscolltrefethen2002] trình bày lời giải số của bài toán tham số của @sec:conf-schwarz-christoffel. Trong Mathlib, @def:conf-conformal là `ConformalAt`, và @thm:conf-holomorphic-conformal là `DifferentiableAt.conformalAt`. Đĩa là `Complex.UnitDisc` và nửa mặt phẳng trên là `UpperHalfPlane`. Bổ đề Schwarz là `Complex.norm_le_norm_of_mapsTo_ball` và `Complex.norm_deriv_le_one_of_mapsTo_ball` [@mathlib2026]. Tỉ số kép, @thm:conf-disc-automorphisms, @thm:conf-schwarz-pick, @thm:conf-types và @thm:conf-schwarz-christoffel không có trong Mathlib ở các dạng này.
