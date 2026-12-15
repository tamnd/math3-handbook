---
title: Số nguyên tố và đồng dư
source: content/F1-proofs/09-primes-congruences/index.md
source_hash: "dc22ddff"
translator: agent
reviewed_by: ""
---

Hãy viết các số từ 1 đến 100 thành mười hàng. Khoanh tròn số 2, rồi gạch bỏ cứ hai số một sau nó: 4, 6, 8, và cứ thế. Số tiếp theo chưa bị gạch là 3. Khoanh tròn nó, rồi gạch bỏ cứ ba số một sau nó. Tiếp tục như vậy với 5 và với 7. Các số còn lại là các số nguyên tố không vượt quá 100, và @fig:sieve-100 cho thấy chúng. Có 25 số như vậy, và chúng không theo một quy luật đơn giản nào: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, và cứ thế.

::: figure fig:sieve-100 {fig=f1-sieve-100 width=0.62}
Sàng Eratosthenes trên các số từ 1 đến 100. 25 số nguyên tố được tô màu. Mỗi số còn lại từ 4 trở đi có một nét gạch chỉ ước nguyên tố nhỏ nhất của nó. Nét đi lên ứng với 2, nét đi xuống ứng với 3, nét nằm ngang ứng với 5 và nét thẳng đứng ứng với 7. Không số nào đến 100 cần một thừa số lớn hơn, vì $11 \cdot 11 = 121$.
:::

Các số nguyên tố là những nguyên tử của phép nhân. Mỗi số tự nhiên từ 2 trở đi là một tích các số nguyên tố, và chỉ theo một cách. Chương này chứng minh sự kiện đó, định lý cơ bản của số học, bằng các công cụ của Chương 8. Sau đó chương chuyển sang phép tính với số dư. Trên mặt đồng hồ, 9 giờ sau 7 giờ là 4 giờ, và phép tính kiểu này có những quy tắc riêng, có từ thời Fermat và Euler. Chương kết thúc với RSA, một phương pháp viết mật dựa trên các quy tắc này, và hằng ngày nó bảo vệ các tin nhắn trên internet.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một số có phải là số nguyên tố hay không, và tìm các số nguyên tố không vượt quá $n$ bằng sàng Eratosthenes;
- chứng minh bổ đề Euclid và định lý Euclid về sự tồn tại vô hạn số nguyên tố;
- chứng minh rằng phân tích ra thừa số nguyên tố tồn tại và duy nhất, và dùng nó để tìm các ước, ước chung lớn nhất và bội chung nhỏ nhất;
- tính toán với đồng dư, tìm nghịch đảo theo môđun $n$, và biết khi nào nghịch đảo tồn tại;
- chứng minh định lý Fermat nhỏ và định lý Euler, và tính các lũy thừa lớn theo môđun $n$;
- giải hệ hai đồng dư có các môđun nguyên tố cùng nhau bằng định lý phần dư Trung Hoa;
- giải thích vì sao RSA hoạt động, với các số nhỏ.

## Kiến thức cần có

Chương này xây dựng trên Chương 8: tính chia hết (@def:divides), thuật toán chia (@thm:division-algorithm), ước chung lớn nhất và đẳng thức Bézout (@thm:bezout), và bổ đề cho phép giản ước một thừa số nguyên tố cùng nhau (@lem:div-coprime-divides). Từ Chương 7, bạn cần quy nạp mạnh (@thm:strong-induction) và sự kiện mỗi $n \geq 2$ là một tích các số nguyên tố (@prop:ind-prime-product). Từ Chương 6, bạn cần đồng dư theo môđun $n$ (@ex:rel-congruence) và các lớp $\mathbb{Z}_n$ (@ex:rel-integers-mod-n).
