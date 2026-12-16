---
title: "Từ trong Lean"
source: content/D12-algorithms/10-strings/08-str-lean.md
source_hash: "95ab3e4b"
translator: agent
reviewed_by: ""
---

## Tiền tố, hậu tố và biên {#sec:str-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Mathlib xem các từ như các danh sách. Nó viết `u <+: w` cho `List.IsPrefix u w`, `u <:+ w` cho `List.IsSuffix u w`, và `u <:+: w` cho `List.IsInfix u w`, quan hệ từ con. Các bổ đề `List.prefix_append`, `List.suffix_append` và `List.infix_append` cho ba quan hệ này đối với các phần của một phép ghép. Phép thử Boole `List.isPrefixOf` là thứ một chương trình chạy, và `List.isPrefixOf_iff_prefix` nói rằng nó quyết định quan hệ này. Đoạn mã định nghĩa biên như trong @def:str-border và kiểm tra hai trường hợp bằng `decide`.

```lean
-- prefixes, suffixes and factors of a word
example : [1, 2] <+: [1, 2, 3] := List.prefix_append [1, 2] [3]
example : [2, 3] <:+ [1, 2, 3] := List.suffix_append [1] [2, 3]
example : [2] <:+: [1, 2, 3] := List.infix_append [1] [2] [3]

-- the test isPrefixOf decides the relation of being a prefix
example (u w : List Char) : u.isPrefixOf w = true ↔ u <+: w := List.isPrefixOf_iff_prefix

-- a border of w is a proper prefix that is also a suffix
def IsBorder (u w : List Char) : Prop := u <+: w ∧ u <:+ w ∧ u.length < w.length

instance (u w : List Char) : Decidable (IsBorder u w) := by
  unfold IsBorder; infer_instance

example : IsBorder ['a', 'b', 'a'] ['a', 'b', 'a', 'c', 'a', 'b', 'a'] := by decide
example : ¬ IsBorder ['a', 'b'] ['a', 'b', 'a', 'c', 'a', 'b', 'a'] := by decide

-- two prefixes of the same word: the shorter one is a prefix of the longer one
example (u v w : List Char) (hu : u <+: w) (hv : v <+: w) (h : u.length ≤ v.length) :
    u <+: v :=
  List.prefix_of_prefix_length_le hu hv h
```

Ví dụ cuối là sự kiện nằm sau @prop:str-border-chain: hai tiền tố của một từ so sánh được với nhau, và tiền tố ngắn hơn là một tiền tố của tiền tố dài hơn. Bổ đề `List.prefix_of_prefix_length_le` phát biểu điều này cho các danh sách thuộc kiểu bất kỳ.

## Chu kỳ và định lý Fine-Wilf

Mathlib định nghĩa `List.HasPeriod w p` là `w <+: take p w ++ w`. Từ $w$ là một tiền tố của $w$ dịch sang phải $p$ chỗ, với $p$ chữ cái đầu đặt ở phía trước. Đây là sự chồng lên chính nó của $w$, như trong @prop:str-period-border. Bổ đề `List.hasPeriod_iff_getElem?` cho dạng của @def:str-period. Khác với chương này, Mathlib cho phép $p = 0$, một chu kỳ của mọi danh sách. Định lý `List.HasPeriod.gcd` là @thm:str-fine-wilf, với cận được viết là `p + q - p.gcd q ≤ w.length`. Chứng minh của nó trong Mathlib cũng đi theo thuật toán Euclid.

```lean
-- periods: w has period p when w is a prefix of (take p w) ++ w
example : List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 3 := by
  unfold List.HasPeriod; decide
example : List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 5 := by
  unfold List.HasPeriod; decide
example : ¬ List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 1 := by
  unfold List.HasPeriod; decide

-- the theorem of Fine and Wilf, as stated in Mathlib
example {α : Type} (w : List α) (p q : ℕ) (hp : w.HasPeriod p) (hq : w.HasPeriod q)
    (len : p + q - p.gcd q ≤ w.length) : w.HasPeriod (p.gcd q) :=
  List.HasPeriod.gcd hp hq len

-- periods 5 and 3 on 7 letters force period 1
example {α : Type} (w : List α) (h5 : w.HasPeriod 5) (h3 : w.HasPeriod 3)
    (len : 7 ≤ w.length) : w.HasPeriod 1 := by
  have := List.HasPeriod.gcd h5 h3 (by norm_num; omega)
  simpa using this
```

Ba phép kiểm tra bằng `decide` là từ abaaba của @fig:str-fine-wilf. Ví dụ cuối áp dụng định lý cho các chu kỳ 5 và 3. Điều kiện phụ $5 + 3 - \gcd(5, 3) \le n$ rút gọn thành $7 \le n$ bằng `norm_num`, và `simpa` viết lại `Nat.gcd 5 3` thành 1.

## Hàm tiền tố và mảng hậu tố theo định nghĩa

Các thuật toán của chương không có trong Mathlib, nhưng đặc tả của chúng ngắn. Hàm `prefixFn` tính $\pi(q)$ theo @def:str-prefix-function: nó thử mọi độ dài $k < q$ và giữ $k$ lớn nhất mà $k$ chữ cái đầu bằng $k$ chữ cái cuối. Hàm `suffixArray` sắp xếp các vị trí theo các hậu tố của chúng theo thứ tự từ điển của các danh sách, tức là `List.Lex` đối với thứ tự của các chữ cái. Cả hai đều mất thời gian vượt xa các cận của chương, và chúng dùng để kiểm tra.

```lean
-- the prefix function by its definition: the longest proper border of the first q letters
def prefixFn (p : List Char) (q : ℕ) : ℕ :=
  let w := p.take q
  ((List.range q).filter (fun k => w.take k == w.drop (q - k))).foldl max 0

#eval (List.range' 1 7).map (prefixFn "ababaca".toList)
-- [0, 0, 1, 2, 3, 0, 1]

-- the suffix array of banana: the start positions of the suffixes in sorted order
def suffixArray (s : List Char) : List ℕ :=
  (List.range s.length).mergeSort (fun i j => decide (s.drop i ≤ s.drop j))

#eval suffixArray "banana".toList
-- [5, 3, 1, 0, 4, 2]
```

Các đầu ra khớp với @fig:str-automaton và @fig:str-suffix-array. Các cận của @thm:str-kmp và @thm:str-kasai, và tính đúng đắn của các thuật toán nhanh, không có trong Mathlib. Một chứng minh của @thm:str-kmp trong Lean sẽ phát biểu bất biến $q = \sigma(t[0:i])$ của chứng minh và mang nó qua vòng lặp.
