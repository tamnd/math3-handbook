---
title: Có vô hạn số nguyên tố
source: content/F1-proofs/09-primes-congruences/02-infinitely-many-primes.md
source_hash: "e23a1d87"
translator: agent
reviewed_by: ""
---

Các số nguyên tố thưa dần khi các số lớn lên. Có 25 số nguyên tố không vượt quá 100, rồi 21 số giữa 100 và 200, và chỉ 14 số giữa 900 và 1000. Đến 10000 có 1229 số nguyên tố, khoảng một số trong tám số. Các số nguyên tố có dừng lại ở đâu đó không, để từ một chỗ nào đó trở đi mọi số đều là hợp số? Euclid đã trả lời câu hỏi này khoảng 2300 năm trước, và chứng minh của ông vẫn là chứng minh mà mỗi nhà toán học học đầu tiên.

## Định lý Euclid

Mệnh đề “có vô hạn số nguyên tố” nói về một tập vô hạn. Euclid phát biểu nó ở một dạng chỉ nói về các danh sách hữu hạn: không danh sách hữu hạn nào chứa mọi số nguyên tố.

::: theorem thm:infinitely-many-primes (Định lý Euclid)
Có vô hạn số nguyên tố. Chính xác hơn, với mỗi danh sách hữu hạn $p_1, \dots, p_k$ các số nguyên tố, có một số nguyên tố không nằm trong danh sách.
:::

::: lean thm:infinitely-many-primes
:::

Trước khi chứng minh, hãy thử ý tưởng trên một danh sách. Lấy danh sách 2, 3, 5. Nhân lại rồi cộng 1: $N = 2 \cdot 3 \cdot 5 + 1 = 31$. Khi chia cho 2, 3 hay 5, số 31 đều dư 1, nên không số nào trong chúng chia hết nó. Nhưng 31 có một ước nguyên tố, ở đây là chính 31, và số nguyên tố đó không nằm trong danh sách.

::: proof
Đặt $N = p_1 p_2 \cdots p_k + 1$. Khi đó $N \geq 2$, nên $N$ có một ước nguyên tố $q$ (@ex:ind-prime-divisor). Giả sử $q$ nằm trong danh sách, chẳng hạn $q = p_i$. Khi đó $q$ chia hết tích $p_1 \cdots p_k$, và nó chia hết $N$, nên nó chia hết hiệu $N - p_1 \cdots p_k = 1$. Không số nguyên tố nào chia hết 1. Vậy $q$ không nằm trong danh sách.
:::

Chứng minh này là một phép dựng: từ mỗi danh sách, nó tạo ra một số nguyên tố mới. Số nguyên tố mới không nhất thiết là chính $N$. Với danh sách 2, 3, 5, 7, 11, 13, số $N = 30031 = 59 \cdot 509$ là hợp số, và chứng minh cho các số nguyên tố mới 59 và 509.

::: example ex:pc-factorial-plus-one (Dạng thứ hai của chứng minh)
Sau đây là một biến thể mà bạn sẽ gặp lại trong Lean ở @exr:pc-lean-euclid. Với mỗi số tự nhiên $n$, có một số nguyên tố $p > n$. Cho $p$ là một ước nguyên tố của $n! + 1$; ước này tồn tại vì $n! + 1 \geq 2$. Nếu $p \leq n$, thì $p$ là một trong các thừa số của $n! = 1 \cdot 2 \cdots n$, nên $p \mid n!$, và khi đó $p \mid (n! + 1) - n! = 1$. Điều này không thể xảy ra, nên $p > n$. Với $n = 4$: $4! + 1 = 25 = 5 \cdot 5$, và $5 > 4$.
:::

## Khoảng cách giữa các số nguyên tố

Có vô hạn số nguyên tố không có nghĩa là các số nguyên tố xuất hiện dày. Mệnh đề sau tìm ra những đoạn trên trục số không có số nguyên tố nào.

::: proposition prop:pc-prime-gaps (Những khoảng cách dài)
Với mỗi $n \geq 2$, $n - 1$ số liên tiếp $n! + 2, n! + 3, \dots, n! + n$ đều là hợp số.
:::

::: proof
Cho $2 \leq k \leq n$. Khi đó $k \mid n!$ và $k \mid k$, nên $k \mid n! + k$. Vì $2 \leq k < n! + k$, số $n! + k$ là hợp số.
:::

::: lean prop:pc-prime-gaps
:::

Với $n = 5$, mệnh đề cho các hợp số 122, 123, 124 và 125. Những dãy ngắn hơn xuất hiện sớm hơn nhiều: 24, 25, 26, 27 và 28 là năm hợp số liên tiếp. Mệnh đề cho một dãy có độ dài tùy ý, nhưng không cho dãy đầu tiên như vậy.

Có bao nhiêu số nguyên tố không vượt quá $x$? Từ các bảng số, Gauss đoán rằng số đó xấp xỉ $x / \ln x$, và dự đoán này, định lý số nguyên tố, được chứng minh năm 1896. Với $x = 10000$, công thức cho khoảng 1086, so với giá trị đúng là 1229. Chứng minh cần đến giải tích, và nó vượt xa chương này. Phần ghi chú ở cuối chương có một tài liệu tham khảo.

::: pitfall pit:pc-euclid-number-prime
Chứng minh của @thm:infinitely-many-primes không nói rằng $p_1 \cdots p_k + 1$ là số nguyên tố. Một số trong các số này là số nguyên tố: 3, 7, 31, 211 và 2311 đều là số nguyên tố. Nhưng $30031 = 59 \cdot 509$ thì không. Chứng minh chỉ nói rằng mỗi ước nguyên tố của số đó là một số nguyên tố mới. Một chứng minh khẳng định “$N$ là số nguyên tố, vì không $p_i$ nào chia hết nó” là sai, vì $N$ có thể có những ước nguyên tố không nằm trong danh sách.
:::

::: check chk:pc-infinite
1. Hãy áp dụng chứng minh cho danh sách 2, 7. Nó cho những số nguyên tố mới nào?
2. Chứng minh dùng điều kiện $N \geq 2$ ở đâu?
3. Hãy dùng @prop:pc-prime-gaps để tìm sáu hợp số liên tiếp.
:::
