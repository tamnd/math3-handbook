---
title: Ghi chú
source: content/F1-proofs/09-primes-congruences/notes.md
source_hash: "04367310"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cái sàng mang tên Eratosthenes xứ Cyrene, người sống vào thế kỷ thứ ba trước Công nguyên và cũng là người đã đo kích thước Trái Đất. Bộ Cơ sở của Euclid, viết sớm hơn một chút, chứa hai định lý cổ nhất của chương này. Mệnh đề 30 của Quyển VII là bổ đề Euclid: nếu một số nguyên tố đo được tích của hai số, thì nó đo được một trong hai số đó [@joyce1996d]. Mệnh đề 20 của Quyển IX nói rằng “các số nguyên tố nhiều hơn mọi số lượng các số nguyên tố cho trước”, đó là @thm:infinitely-many-primes với chứng minh của @sec:infinitely-many-primes [@joyce1996b]. Euclid không phát biểu tính duy nhất của phân tích. Gauss đưa ra chứng minh đầy đủ đầu tiên cho nó năm 1801.

Pierre de Fermat phát biểu định lý nhỏ của ông trong một lá thư năm 1640, không kèm chứng minh. Leonhard Euler công bố các chứng minh đầu tiên trong những năm 1730 và 1740, và về sau chứng minh dạng tổng quát với hàm $\varphi$. Carl Friedrich Gauss đưa ra ký hiệu $\equiv$ và từ “đồng dư” trong cuốn Disquisitiones Arithmeticae năm 1801 của ông, và cùng với chúng, ông biến số học theo môđun $n$ thành một môn riêng [@stillwell2010]. Bài toán của Sunzi ở @ex:pc-sunzi là ví dụ cổ nhất được biết của định lý phần dư Trung Hoa. Knuth kể lại lịch sử của nó, cùng phương pháp tổng quát mà Qin Jiushao công bố năm 1247 [@knuth1997, Mục 4.3.2].

Suốt hai nghìn năm, lý thuyết số không có ứng dụng nào ngoài toán học. Điều đó thay đổi năm 1977, khi Rivest, Shamir và Adleman tìm ra lược đồ của @sec:rsa. Bài báo năm 1978 của họ cũng là nơi các tên Alice và Bob xuất hiện lần đầu [@rivest1978]. Chứng minh ở @exr:pc-zagier rằng mỗi số nguyên tố $p \equiv 1 \pmod{4}$ là tổng của hai số chính phương, một định lý do Fermat phát biểu và Euler chứng minh, đã được Don Zagier công bố trong một bài báo chỉ có một câu [@zagier1990].

## Đi tiếp từ đây

Các lớp đồng dư theo môđun $n$ với phép cộng và phép nhân của chúng tạo thành vành $\mathbb{Z}_n$, và với một số nguyên tố $p$, mỗi lớp khác không đều có nghịch đảo, nên $\mathbb{Z}_p$ là một trường. Các tập về đại số bắt đầu từ những ví dụ này. Ở đó, định lý Fermat và định lý Euler trở thành những trường hợp riêng của định lý Lagrange về cấp của một nhóm con, và định lý phần dư Trung Hoa trở thành phát biểu rằng $\mathbb{Z}_{mn}$ và $\mathbb{Z}_m \times \mathbb{Z}_n$ là cùng một vành khi $\gcd(m, n) = 1$. Số các số nguyên tố không vượt quá $x$, xấp xỉ $x / \ln x$, là định lý số nguyên tố, cần đến giải tích. Chương 12 trở lại các chứng minh Lean của chương này, và D1 Toán rời rạc dùng số học theo môđun $n$ cho phép băm và cho các mã.

## Sách khác

Hardy và Wright trình bày mọi kết quả của chương này, cùng nhiều kết quả khác nữa [@hardy2008]. Cuốn lịch sử của Stillwell đặt chúng vào bối cảnh [@stillwell2010]. Cuốn sách về các kỷ lục số nguyên tố của Ribenboim kể câu chuyện về cuộc tìm kiếm các số nguyên tố lớn, về những số như 341 và 561 đánh lừa phép thử Fermat, và về những phép thử hiệu quả [@ribenboim1996]. Tập thứ hai của Knuth giải thích cách máy tính làm số học theo môđun $n$ với các số lớn, và cách chúng kiểm tra số nguyên tố và phân tích ra thừa số [@knuth1997]. Hammack trình bày đồng dư ở mức của chương này [@hammack2018]. Trong Mathlib, các số nguyên tố là `Nat.Prime`, bổ đề Euclid là `Nat.Prime.dvd_mul`, định lý Euclid là `Nat.exists_infinite_primes`, và phân tích ra thừa số là `Nat.primeFactorsList`. Đồng dư là `Int.ModEq`, các lớp đồng dư tạo thành `ZMod n`, định lý Fermat là `ZMod.pow_card_sub_one_eq_one`, $\varphi$ là `Nat.totient` cùng với định lý Euler `Nat.ModEq.pow_totient`, và định lý phần dư Trung Hoa là `Nat.chineseRemainder` [@mathlib2026].
