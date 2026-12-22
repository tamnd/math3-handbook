---
title: "Ghi chú"
source: content/A7-commutative-algebra/01-prime-spectrum/notes.md
source_hash: "bfea44ba"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1921 của Noether về lý thuyết iđêan trong vành đã đưa các iđêan của một vành giao hoán, cùng điều kiện xích của chúng, thành đối tượng nghiên cứu chính [@noether1921]. Krull lấy các iđêan nguyên tố làm khái niệm cơ bản. Năm 1928 ông nghiên cứu các xích iđêan nguyên tố và chứng minh định lý iđêan chính, khởi đầu của lý thuyết số chiều [@krull1928b]. Năm 1929 ông chứng minh, bằng một phép sắp thứ tự tốt trên vành, rằng mọi iđêan thực sự đều nằm trong một iđêan tối đại [@krull1929]. Chứng minh của @thm:prsp-nilradical dùng cùng ý tưởng đó dưới dạng bổ đề Zorn. Việc xem tập mọi iđêan nguyên tố như một không gian đến muộn hơn, từ hình học đại số. Cuốn Sách Đỏ của Mumford vẽ $\operatorname{Spec}\mathbb{Z}[x]$ như một mặt phẳng phía trên đường thẳng $\operatorname{Spec}\mathbb{Z}$, chính là bức tranh của @fig:prsp-opening [@mumford1999]. Năm 1969 Hochster tìm ra những không gian tôpô nào là phổ của các vành [@hochster1969].

## Đi tiếp từ đây

Chương 2 gắn một vành địa phương với mỗi điểm của phổ và tìm các iđêan nguyên tố của một vành các thương. Chương 6 chứng minh định lý không điểm Hilbert, kết quả xác định các điểm đóng của $\operatorname{Spec} k[x_1, \dots, x_n]$ với $k$ đóng đại số, và tính $\dim k[x_1, \dots, x_n] = n$. Chương 7 chứng minh định lý iđêan chính và cho thấy các iđêan nguyên tố của một vành Noether có độ cao hữu hạn.

Trong Mathlib [@mathlib2026], phổ là `PrimeSpectrum`, với tôpô `PrimeSpectrum.zariskiTopology`. Các tập $V(I)$ và $D(f)$ là `PrimeSpectrum.zeroLocus` và `PrimeSpectrum.basicOpen`. Ánh xạ của @prop:prsp-functorial là `PrimeSpectrum.comap`, và @thm:prsp-nilradical là `nilradical_eq_sInf`. @thm:prsp-correspondence là `PrimeSpectrum.vanishingIdeal_zeroLocus_eq_radical` cùng với `PrimeSpectrum.zeroLocus_vanishingIdeal_eq_closure`. @thm:prsp-irreducible là `PrimeSpectrum.isIrreducible_iff_vanishingIdeal_isPrime`. Các iđêan nguyên tố tối tiểu là `Ideal.minimalPrimes`, chiều Krull là `ringKrullDim`, và độ cao là `Ideal.height`, và với một iđêan nguyên tố `p : PrimeSpectrum R` nó là `Order.height p` theo `PrimeSpectrum.height_eq_orderHeight`. @prop:prsp-dim-zx chưa có trong Mathlib dưới dạng này.

## Sách khác

[@atiyahmacdonald1969, Chapter 1] chứng minh các sự kiện về căn lũy linh và căn, và các bài tập trong Chương 1 của sách phát triển tôpô Zariski. [@eisenbud1995, Chapter 1] lần theo nguồn gốc của môn học trong lý thuyết số và hình học, và nối các iđêan với các đa tạp. [@matsumura1986, Chapter 2] trình bày phổ và đi những bước đầu tiên trong lý thuyết số chiều.
