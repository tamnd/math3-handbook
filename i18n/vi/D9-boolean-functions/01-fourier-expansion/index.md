---
title: "Khai triển Fourier trên hình lập phương Boole"
source: content/D9-boolean-functions/01-fourier-expansion/index.md
source_hash: "e1f6086a"
translator: agent
reviewed_by: ""
---

Một hàm của $n$ bit là một bảng gồm $2^n$ giá trị. Chương này viết mỗi bảng như vậy theo một cách thứ hai, dưới dạng một đa thức của các bit, với một hệ số cho mỗi tập các bit. Các hệ số cho biết hàm nhìn thấy những tập bit nào, và mạnh đến mức nào. Chúng là công cụ của cả cuốn sách này.

::: figure fig:wcub-majority {fig=d9-wcub-majority width=0.55}
Đa số của ba phiếu trên hình lập phương $\{-1, 1\}^3$. Một đỉnh tô kín có giá trị $-1$ và một đỉnh rỗng có giá trị $1$. Mỗi đỉnh được ghi các dấu của nó. Bốn đỉnh tô kín là các đầu vào có ít nhất hai dấu $-1$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết mỗi hàm trên $\{-1, 1\}^n$ thành một đa thức đa tuyến tính, chứng minh rằng đa thức đó là duy nhất, và tính các hệ số của nó bằng trung bình hoặc bằng phép nội suy;
- tính trung bình, phương sai và các trọng lượng $W^k[f]$ bằng đẳng thức Plancherel và đẳng thức Parseval, và đọc bình phương các hệ số của một hàm Boole như một phân phối xác suất trên các tập;
- tìm các hệ số của một tích chập, của một trung bình theo một số tọa độ và của một hạn chế;
- suy ra các hệ số của các hàm độc tài (dictator), các hàm chẵn lẻ, AND, tích trong modulo 2 và hàm đa số của $n$ bit;
- tính tất cả $2^n$ hệ số bằng $n 2^n$ phép cộng và phép trừ, và chứng minh nguyên lý bất định cùng các trường hợp dấu bằng của nó cho các hình lập phương con và các không gian con;
- dùng nhóm $\mathbb{F}_2^n$, các không gian con của nó và linh hóa tử của chúng, và công thức Poisson cho trung bình trên một không gian con.

## Kiến thức cần có

Bạn cần [[vector-space|không gian vectơ]], [[inner-product|tích trong]] và [[orthonormal-basis|cơ sở trực chuẩn]] cùng đẳng thức cho các tọa độ (@def:orthonormal, @prop:orth-parseval) từ A1. Bạn cần [[finite-probability-space|không gian xác suất hữu hạn]] (@def:finite-probability-space), [[expectation|kỳ vọng]], [[variance|phương sai]] và tính độc lập của các biến ngẫu nhiên. @sec:wcub-group dùng các không gian con của một không gian vectơ trên trường $\mathbb{F}_2$ có hai phần tử, và số phần tử của các không gian con đó. [[hypercube-graph|Đồ thị siêu lập phương]] $Q_n$ (@def:graph-hypercube) cho hình ảnh của hình lập phương.
