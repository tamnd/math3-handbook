---
title: Phép thử nguyên tố và phân tích thừa số
source: content/T1-elementary-number-theory/11-primality-factoring/index.md
source_hash: "f268dfa0"
translator: agent
reviewed_by: ""
---

Số $n = 561$ có nguyên tố không? Viết $n - 1 = 560 = 2^4 \cdot 35$ và tính $2^{35} \bmod 561 = 263$. Bình phương bốn lần cho $166$, $67$, $1$ và $1$. @fig:prt-opening vẽ dãy này. Vì $67^2 \equiv 1$ nhưng $67 \not\equiv \pm 1 \pmod{561}$, số $67^2 - 1 = 66 \cdot 68$ là bội của 561 trong khi không thừa số nào là bội của 561. Vậy $\gcd(66, 561) = 33$ và $\gcd(68, 561) = 17$ là các ước thực sự. Một số nguyên tố $n$ không bao giờ có một căn bậc hai của 1 như thế, nên 561 là hợp số, dù $2^{560} \equiv 1 \pmod{561}$ vượt qua phép thử Fermat.

::: figure fig:prt-opening {fig=t1-prt-opening width=0.95}
Dãy $a^d, a^{2d}, \dots, a^{2^s d} \bmod n$ với $a = 2$, trong đó $n - 1 = 2^s d$ với $d$ lẻ. Với số Carmichael $561$, dãy là $263, 166, 67, 1, 1$: số hạng 67 bình phương thành 1 nhưng không bằng $\pm 1$, nên 561 là hợp số. Với số nguyên tố $577$, dãy $512, 186, 553, 576, 1, 1, 1$ gặp $-1 = 576$ trước số 1 đầu tiên.
:::

Chương này kiểm tra tính nguyên tố của các số có hàng trăm chữ số, và tìm cách phân tích chúng ra thừa số. Các phép thử dùng lũy thừa modulo $n$ thì nhanh. Một hợp số gần như luôn trượt các phép thử đó, nhưng vượt qua không phải là một chứng minh, và chương này cũng đưa ra các phép thử chứng minh được tính nguyên tố khi biết phân tích của $n - 1$ hoặc $n + 1$. Phân tích thừa số khó hơn nhiều. Các phương pháp tốt nhất chậm hơn rất nhiều so với các phép thử, và RSA dựa trên khoảng cách này.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm số phép toán chữ số của một lũy thừa modulo, và giải thích vì sao phép chia thử thất bại với $n$ lớn;
- chạy các phép thử Fermat, Solovay-Strassen và Miller-Rabin, và chặn tỉ lệ các cơ sở nói dối;
- nhận ra các số Carmichael bằng tiêu chuẩn Korselt;
- chứng minh tính nguyên tố bằng phép thử Lucas, phép thử Pocklington, phép thử Pépin và phép thử Lucas-Lehmer;
- phân tích các số ra thừa số bằng phương pháp Fermat và các phương pháp $p - 1$ và rho của Pollard;
- tạo khóa RSA, giải mã bằng định lý phần dư Trung Hoa, và kể tên các cách tấn công RSA.

## Kiến thức cần có

Từ F1, bạn cần định lý Fermat (@thm:fermat-little), cái bẫy của mệnh đề đảo của nó (@pit:pc-fermat-converse) và RSA (@prop:pc-rsa-correct). Từ tập này, bạn cần ánh xạ phần dư Trung Hoa (@thm:zn-crt-map) và chi phí của phép bình phương lặp (@prop:zn-power-cost). Bạn cũng cần cấp của một phần tử khả nghịch và các căn nguyên thủy (@def:ord-order, @prop:ord-test, @thm:ord-which-n), hàm Carmichael (@def:ord-carmichael), tiêu chuẩn Euler (@thm:qres-euler-criterion) và ký hiệu Jacobi (@def:rcp-jacobi).
