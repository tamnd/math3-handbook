---
title: Ghi chú
source: content/S21-counting-and-probability/05-binomial-expansion/notes.md
source_hash: "f2e47dc2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các khai triển của $(a + b)^n$ với $n$ nhỏ đã có từ lâu. Al-Karaji, người làm việc ở Baghdad vào khoảng năm 1000, đã tính $(a + b)^3$ và $(a + b)^4$, và ông lập một bảng các hệ số trông giống tam giác Pascal đặt nằm nghiêng [@oconnor1999ka]. Ta biết công trình này qua các tác phẩm sau đó của al-Samaw'al, người mô tả cách al-Karaji điền vào bảng, bắt đầu từ các số 1. Al-Karaji lập luận từ $n = 1$ đến $n = 2$, và cứ thế đến khoảng $n = 5$, rồi nói rằng quá trình này có thể tiếp tục mãi. Đây chưa phải là một chứng minh bằng quy nạp, nhưng là một bước tiến về phía đó [@oconnor1999ka].

Blaise Pascal viết chuyên luận về tam giác số học của ông năm 1654. Ông chứng minh một số tính chất của các số trong tam giác bằng một lập luận mà ngày nay ta gọi là quy nạp [@edwards2002]. Cuốn sách của Edwards kể lịch sử của tam giác trước và sau Pascal.

Isaac Newton đi xa hơn. Tháng 6 năm 1676, ông viết một lá thư cho Henry Oldenburg và mô tả định lý nhị thức tổng quát, mà ông đã tìm ra mười hai năm trước đó. Trong lá thư này, ông viết các số mũ là phân số và số âm theo ký hiệu hiện đại [@miller2026o]. Công trình của ông về định lý nhị thức dùng các phương pháp nội suy mà John Wallis đã công bố trong cuốn *Arithmetica infinitorum* năm 1656 [@oconnor2002w; @wallis1656].

## Đi tiếp đến đâu

Chương 12 dùng định lý nhị thức với $a = 1 - p$ và $b = p$: các xác suất của 0, 1, ..., $n$ lần thành công trong $n$ phép thử là các số hạng của $\left((1 - p) + p\right)^n = 1$, nên chúng có tổng bằng 1. Tổng trong @prop:bnt-chair cho số lần thành công trung bình. Trong S24, hệ số góc của đường cong $y = x^n$ cần $(x + h)^n = x^n + n x^{n-1} h + \dots$, tức là hai số hạng đầu của định lý. N1 Giải tích mở rộng định lý cho $(1 + x)^r$ với mọi số thực $r$, dưới dạng một tổng vô hạn khi $|x| < 1$. Đây là định lý tổng quát mà Newton đã tìm ra. D1 Toán rời rạc dùng $(1 + x)^n$ làm ví dụ đầu tiên của một hàm sinh, một đa thức chứa cả một hàng các số đếm.

## Các sách khác

Patrick [@patrick2007] trình bày định lý nhị thức với nhiều bài toán ngắn từ các kỳ thi, theo thứ tự của chương này. Graham, Knuth và Patashnik [@graham1994, Chapter 5] tập hợp rất nhiều đẳng thức của các hệ số nhị thức và chứng minh chúng bằng đại số. Benjamin và Quinn [@benjamin2003] chứng minh các đẳng thức như vậy bằng cách đếm, như @prop:bnt-chair, và đưa ra nhiều chứng minh khác thuộc loại này.
