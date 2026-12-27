# Concept encyclopedia

Stable identifiers, lecture backlinks and related concepts.

## Metaprogramming {#metaprogramming}

A program maps input data to output data through algorithms and data structures. A metaprogram maps parameters or program representations to other programs or changes their behavior. The generated artifact may be source text, an abstract syntax tree (AST), a class, or executable instructions. The distinction is the level at which computation acts, not a particular language.

**Lectures:** [1. Introduction to metaprogramming](../lectures/01.md)

**Related:** [Code Generation](#code-generation), [Dsl](#dsl), [Higher Order Function](#higher-order-function), [Reflection](#reflection)

## Reflection {#reflection}

Introspection examines the structure of a program; intercession modifies it. Python metaclasses construct classes and can insert attributes at class creation. Java reflection can inspect members at runtime. Proxy objects intercept operations without changing the caller. A metaobject describes or controls a base object.

**Lectures:** [1. Introduction to metaprogramming](../lectures/01.md)

**Related:** [Code Generation](#code-generation), [Dsl](#dsl), [Higher Order Function](#higher-order-function), [Metaprogramming](#metaprogramming)

## Code Generation {#code-generation}

A shell script may emit a configured executable script. Templates instantiate code based on parameters. A domain-specific language restricts vocabulary to a particular problem and can be interpreted or translated. Higher-order functions accept or return functions and enable behavior parameterization; they are not necessarily code generators.

**Lectures:** [1. Introduction to metaprogramming](../lectures/01.md)

**Related:** [Dsl](#dsl), [Higher Order Function](#higher-order-function), [Metaprogramming](#metaprogramming), [Reflection](#reflection)

## Dsl {#dsl}

A shell script may emit a configured executable script. Templates instantiate code based on parameters. A domain-specific language restricts vocabulary to a particular problem and can be interpreted or translated. Higher-order functions accept or return functions and enable behavior parameterization; they are not necessarily code generators.

**Lectures:** [1. Introduction to metaprogramming](../lectures/01.md)

**Related:** [Code Generation](#code-generation), [Higher Order Function](#higher-order-function), [Metaprogramming](#metaprogramming), [Reflection](#reflection)

## Higher Order Function {#higher-order-function}

A shell script may emit a configured executable script. Templates instantiate code based on parameters. A domain-specific language restricts vocabulary to a particular problem and can be interpreted or translated. Higher-order functions accept or return functions and enable behavior parameterization; they are not necessarily code generators.

**Lectures:** [1. Introduction to metaprogramming](../lectures/01.md)

**Related:** [Code Generation](#code-generation), [Dsl](#dsl), [Metaprogramming](#metaprogramming), [Reflection](#reflection)

## Function Template {#function-template}

A function template is a recipe for a family of functions parameterized by types, values or templates. At use, the compiler deduces template arguments from function arguments or accepts explicit arguments. Instantiation compiles a concrete function when needed. The operations used in the body must be valid for the instantiated types.

**Lectures:** [2. C++ template metaprogramming I](../lectures/02.md)

**Related:** [Instantiation](#instantiation), [Macro](#macro), [Specialization](#specialization), [Type Deduction](#type-deduction)

## Type Deduction {#type-deduction}

In template<class T> T max_value(T a,T b), deduction attempts to infer the same T from both arguments. Mixed int and double arguments generally conflict. Separate template parameters permit heterogeneous inputs; return types may be explicitly chosen, deduced with auto (C++14), or expressed through decltype in a trailing return type. Return types alone generally do not participate in ordinary deduction.

**Lectures:** [2. C++ template metaprogramming I](../lectures/02.md)

**Related:** [Function Template](#function-template), [Instantiation](#instantiation), [Macro](#macro), [Specialization](#specialization)

## Instantiation {#instantiation}

A function template is a recipe for a family of functions parameterized by types, values or templates. At use, the compiler deduces template arguments from function arguments or accepts explicit arguments. Instantiation compiles a concrete function when needed. The operations used in the body must be valid for the instantiated types.

**Lectures:** [2. C++ template metaprogramming I](../lectures/02.md)

**Related:** [Function Template](#function-template), [Macro](#macro), [Specialization](#specialization), [Type Deduction](#type-deduction)

## Specialization {#specialization}

Overload resolution selects a viable candidate, after deduction and conversions. Explicit specialization provides an implementation for a fully specified combination of arguments of a function template. Function templates cannot be partially specialized; overloads and constraints often provide a better alternative. Prefer ordinary overloading when behavior depends on an argument shape.

**Lectures:** [2. C++ template metaprogramming I](../lectures/02.md)

**Related:** [Function Template](#function-template), [Instantiation](#instantiation), [Macro](#macro), [Type Deduction](#type-deduction)

## Macro {#macro}

Preprocessor macros substitute token sequences before type checking. Function templates participate in scope, overload resolution and type checking, and evaluate each argument according to normal call semantics. A macro such as SQUARE(x) may evaluate its argument twice; a template function avoids this source of repeated side effects.

**Lectures:** [2. C++ template metaprogramming I](../lectures/02.md)

**Related:** [Function Template](#function-template), [Instantiation](#instantiation), [Specialization](#specialization), [Type Deduction](#type-deduction)

## Class Template {#class-template}

A class template defines a family of types, such as Box<int> and Box<double>. Each specialization is a distinct class type. Member definitions outside the class require the template parameter list and qualified class name. Class template argument deduction (C++17) can infer arguments from constructors.

**Lectures:** [3. C++ template metaprogramming II](../lectures/03.md)

**Related:** [Constant Parameter](#constant-parameter), [Dependent Name](#dependent-name), [Mixin](#mixin), [Static Member](#static-member)

## Constant Parameter {#constant-parameter}

A constant template parameter may encode a size, value or policy. In std::array<T,N>, N is part of the type and determines storage size. C++17 supports template<auto N>. Not every runtime object can be a template argument; constant-expression and permitted-type rules apply.

**Lectures:** [3. C++ template metaprogramming II](../lectures/03.md)

**Related:** [Class Template](#class-template), [Dependent Name](#dependent-name), [Mixin](#mixin), [Static Member](#static-member)

## Dependent Name {#dependent-name}

A class template defines a family of types, such as Box<int> and Box<double>. Each specialization is a distinct class type. Member definitions outside the class require the template parameter list and qualified class name. Class template argument deduction (C++17) can infer arguments from constructors.

**Lectures:** [3. C++ template metaprogramming II](../lectures/03.md)

**Related:** [Class Template](#class-template), [Constant Parameter](#constant-parameter), [Mixin](#mixin), [Static Member](#static-member)

## Mixin {#mixin}

Inheritance from a template parameter lets the derived type extend compatible base behavior. A dependent base's members may need this-> qualification or an explicit base qualification. Multiple inheritance can combine independent policies but risks ambiguous members and undesirable coupling.

**Lectures:** [3. C++ template metaprogramming II](../lectures/03.md)

**Related:** [Class Template](#class-template), [Constant Parameter](#constant-parameter), [Dependent Name](#dependent-name), [Static Member](#static-member)

## Static Member {#static-member}

A class template can have static data members; each instantiated class normally has its own static member. Member function templates cannot be virtual, although ordinary member functions of a class template can be virtual. Constructors, copy/move operations and destructors obey the normal object lifetime rules for each instantiated type.

**Lectures:** [3. C++ template metaprogramming II](../lectures/03.md)

**Related:** [Class Template](#class-template), [Constant Parameter](#constant-parameter), [Dependent Name](#dependent-name), [Mixin](#mixin)

## Partial Specialization {#partial-specialization}

A primary template supplies the default implementation. Full specialization fixes every argument. Partial specialization matches an argument pattern, such as T*, or fixes only some parameters. The compiler selects the most specialized matching candidate; ambiguous matches are errors.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Concept](#concept), [Fold Expression](#fold-expression), [Parameter Pack](#parameter-pack), [Sfinae](#sfinae), [Type Trait](#type-trait)

## Type Trait {#type-trait}

A metafunction maps types or compile-time values to types or values. Common results are member type or static constexpr value. std::is_pointer_v<T> and std::remove_reference_t<T> illustrate type traits. Recursive template instantiation may express compile-time algorithms, although constexpr functions are often more readable.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Concept](#concept), [Fold Expression](#fold-expression), [Parameter Pack](#parameter-pack), [Partial Specialization](#partial-specialization), [Sfinae](#sfinae)

## Parameter Pack {#parameter-pack}

A parameter pack represents zero or more arguments. Pack expansion repeats a pattern over elements. Since C++17, fold expressions combine a pack using an operator. An empty unary fold is permitted for only certain operators; use a binary fold with an identity when appropriate.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Concept](#concept), [Fold Expression](#fold-expression), [Partial Specialization](#partial-specialization), [Sfinae](#sfinae), [Type Trait](#type-trait)

## Fold Expression {#fold-expression}

A parameter pack represents zero or more arguments. Pack expansion repeats a pattern over elements. Since C++17, fold expressions combine a pack using an operator. An empty unary fold is permitted for only certain operators; use a binary fold with an identity when appropriate.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Concept](#concept), [Parameter Pack](#parameter-pack), [Partial Specialization](#partial-specialization), [Sfinae](#sfinae), [Type Trait](#type-trait)

## Sfinae {#sfinae}

Traits and substitution failure (SFINAE) can remove unsuitable overloads. Detection idioms test whether an expression is valid. C++20 concepts express requirements directly and improve overload selection and error messages. Distinguish instantiation of a selected implementation from substitution into candidate signatures.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Concept](#concept), [Fold Expression](#fold-expression), [Parameter Pack](#parameter-pack), [Partial Specialization](#partial-specialization), [Type Trait](#type-trait)

## Concept {#concept}

Traits and substitution failure (SFINAE) can remove unsuitable overloads. Detection idioms test whether an expression is valid. C++20 concepts express requirements directly and improve overload selection and error messages. Distinguish instantiation of a selected implementation from substitution into candidate signatures.

**Lectures:** [4. Advanced C++ template metaprogramming](../lectures/04.md)

**Related:** [Fold Expression](#fold-expression), [Parameter Pack](#parameter-pack), [Partial Specialization](#partial-specialization), [Sfinae](#sfinae), [Type Trait](#type-trait)

## Partial Evaluation {#partial-evaluation}

Evaluate expressions whose operands are static, propagate constants, simplify branches and emit residual operations for unknown values. Side effects, exceptions and termination require care. Unbounded unfolding can make specialization diverge or produce excessive code.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Binding Time](#binding-time), [Horner Rule](#horner-rule), [Lookup Table](#lookup-table), [Loop Unrolling](#loop-unrolling), [Program Slicing](#program-slicing)

## Binding Time {#binding-time}

Let P(s,d) use static inputs s and dynamic inputs d. A specializer constructs a residual program P_s such that P_s(d)=P(s,d) for admissible d. Binding-time analysis separates known computations from deferred computations. Offline specialization precedes execution; online specialization may exploit runtime information.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Horner Rule](#horner-rule), [Lookup Table](#lookup-table), [Loop Unrolling](#loop-unrolling), [Partial Evaluation](#partial-evaluation), [Program Slicing](#program-slicing)

## Loop Unrolling {#loop-unrolling}

Inlining replaces a call with a body under correct binding and control flow. Unrolling duplicates a loop body and can eliminate loop-control overhead when the trip count is known. A static slice for criterion (statement, variable) includes statements whose data or control dependencies may affect the variable there. Slicing and specialization have different goals.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Binding Time](#binding-time), [Horner Rule](#horner-rule), [Lookup Table](#lookup-table), [Partial Evaluation](#partial-evaluation), [Program Slicing](#program-slicing)

## Program Slicing {#program-slicing}

Let P(s,d) use static inputs s and dynamic inputs d. A specializer constructs a residual program P_s such that P_s(d)=P(s,d) for admissible d. Binding-time analysis separates known computations from deferred computations. Offline specialization precedes execution; online specialization may exploit runtime information.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Binding Time](#binding-time), [Horner Rule](#horner-rule), [Lookup Table](#lookup-table), [Loop Unrolling](#loop-unrolling), [Partial Evaluation](#partial-evaluation)

## Lookup Table {#lookup-table}

Precompute samples of expensive functions in a lookup table. This trades runtime computation for storage, and discretization introduces approximation unless every input is represented. Horner's rule rewrites p(x)=a_n x^n+…+a_0 as nested multiply-add operations, requiring n multiplications and n additions.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Binding Time](#binding-time), [Horner Rule](#horner-rule), [Loop Unrolling](#loop-unrolling), [Partial Evaluation](#partial-evaluation), [Program Slicing](#program-slicing)

## Horner Rule {#horner-rule}

Precompute samples of expensive functions in a lookup table. This trades runtime computation for storage, and discretization introduces approximation unless every input is represented. Horner's rule rewrites p(x)=a_n x^n+…+a_0 as nested multiply-add operations, requiring n multiplications and n additions.

**Lectures:** [5. Program and data specialization](../lectures/05.md)

**Related:** [Binding Time](#binding-time), [Lookup Table](#lookup-table), [Loop Unrolling](#loop-unrolling), [Partial Evaluation](#partial-evaluation), [Program Slicing](#program-slicing)

## Java Generics {#java-generics}

Java generics parameterize classes, interfaces and methods with reference types. List<String> exposes a type-safe interface and avoids explicit casts on retrieval. Generic programming isolates algorithms from concrete representations; contracts describe operations that the parameter must support.

**Lectures:** [6. Generic programming in Java I](../lectures/06.md)

**Related:** [Bounded Type](#bounded-type), [Comparable](#comparable), [Generic Method](#generic-method), [Raw Type](#raw-type)

## Bounded Type {#bounded-type}

A bound restricts type arguments and supplies a usable interface to the method body. <T extends Comparable<? super T>> enables comparison. Multiple upper bounds use &, with a class bound first if present; remaining bounds are interfaces.

**Lectures:** [6. Generic programming in Java I](../lectures/06.md)

**Related:** [Comparable](#comparable), [Generic Method](#generic-method), [Java Generics](#java-generics), [Raw Type](#raw-type)

## Generic Method {#generic-method}

Java generics parameterize classes, interfaces and methods with reference types. List<String> exposes a type-safe interface and avoids explicit casts on retrieval. Generic programming isolates algorithms from concrete representations; contracts describe operations that the parameter must support.

**Lectures:** [6. Generic programming in Java I](../lectures/06.md)

**Related:** [Bounded Type](#bounded-type), [Comparable](#comparable), [Java Generics](#java-generics), [Raw Type](#raw-type)

## Comparable {#comparable}

A bound restricts type arguments and supplies a usable interface to the method body. <T extends Comparable<? super T>> enables comparison. Multiple upper bounds use &, with a class bound first if present; remaining bounds are interfaces.

**Lectures:** [6. Generic programming in Java I](../lectures/06.md)

**Related:** [Bounded Type](#bounded-type), [Generic Method](#generic-method), [Java Generics](#java-generics), [Raw Type](#raw-type)

## Raw Type {#raw-type}

Without generics, storing arbitrary Object values loses static guarantees and moves mistakes to runtime casts. Raw types exist for migration but bypass checks and can introduce heap pollution. Avoid unchecked casts, and do not assume generics guarantee non-null values.

**Lectures:** [6. Generic programming in Java I](../lectures/06.md)

**Related:** [Bounded Type](#bounded-type), [Comparable](#comparable), [Generic Method](#generic-method), [Java Generics](#java-generics)

## Type Erasure {#type-erasure}

Java translates generic type parameters to their erasures: Object when unbounded, otherwise the erasure of the leftmost bound. Necessary casts and bridge methods preserve semantics. Runtime objects generally do not carry their actual generic type arguments, though declaration metadata may be available reflectively.

**Lectures:** [7. Generic programming in Java II](../lectures/07.md)

**Related:** [Bridge Method](#bridge-method), [Invariance](#invariance), [Pecs](#pecs), [Wildcard](#wildcard)

## Invariance {#invariance}

Integer extends Number, but List<Integer> is not a subtype of List<Number>. If it were, the latter reference could insert a Double into an Integer list. Wildcards express families of compatible instantiations rather than treating generic arguments covariantly by default.

**Lectures:** [7. Generic programming in Java II](../lectures/07.md)

**Related:** [Bridge Method](#bridge-method), [Pecs](#pecs), [Type Erasure](#type-erasure), [Wildcard](#wildcard)

## Wildcard {#wildcard}

Integer extends Number, but List<Integer> is not a subtype of List<Number>. If it were, the latter reference could insert a Double into an Integer list. Wildcards express families of compatible instantiations rather than treating generic arguments covariantly by default.

**Lectures:** [7. Generic programming in Java II](../lectures/07.md)

**Related:** [Bridge Method](#bridge-method), [Invariance](#invariance), [Pecs](#pecs), [Type Erasure](#type-erasure)

## Pecs {#pecs}

Producer Extends, Consumer Super summarizes the intended flow of data. A copy method can accept a producer List<? extends T> and consumer List<? super T>. Avoid wildcards when an exact type is required for both reading and writing the same collection.

**Lectures:** [7. Generic programming in Java II](../lectures/07.md)

**Related:** [Bridge Method](#bridge-method), [Invariance](#invariance), [Type Erasure](#type-erasure), [Wildcard](#wildcard)

## Bridge Method {#bridge-method}

Java translates generic type parameters to their erasures: Object when unbounded, otherwise the erasure of the leftmost bound. Necessary casts and bridge methods preserve semantics. Runtime objects generally do not carry their actual generic type arguments, though declaration metadata may be available reflectively.

**Lectures:** [7. Generic programming in Java II](../lectures/07.md)

**Related:** [Invariance](#invariance), [Pecs](#pecs), [Type Erasure](#type-erasure), [Wildcard](#wildcard)

## Aspect {#aspect}

Logging, authorization, transactions and monitoring frequently affect many modules. Scattering duplicates implementation across components; tangling combines unrelated concerns in one component. AOP separates a concern into an aspect and defines where it applies.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Advice](#advice), [Crosscutting Concern](#crosscutting-concern), [Join Point](#join-point), [Pointcut](#pointcut), [Weaving](#weaving)

## Join Point {#join-point}

A join point is a well-defined event in program execution, such as method invocation. A pointcut selects join points; advice specifies action. Weaving combines aspect and base program at compile time, load time or through an appropriate runtime mechanism. Supported join points depend on the implementation.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Advice](#advice), [Aspect](#aspect), [Crosscutting Concern](#crosscutting-concern), [Pointcut](#pointcut), [Weaving](#weaving)

## Pointcut {#pointcut}

A join point is a well-defined event in program execution, such as method invocation. A pointcut selects join points; advice specifies action. Weaving combines aspect and base program at compile time, load time or through an appropriate runtime mechanism. Supported join points depend on the implementation.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Advice](#advice), [Aspect](#aspect), [Crosscutting Concern](#crosscutting-concern), [Join Point](#join-point), [Weaving](#weaving)

## Advice {#advice}

A join point is a well-defined event in program execution, such as method invocation. A pointcut selects join points; advice specifies action. Weaving combines aspect and base program at compile time, load time or through an appropriate runtime mechanism. Supported join points depend on the implementation.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Aspect](#aspect), [Crosscutting Concern](#crosscutting-concern), [Join Point](#join-point), [Pointcut](#pointcut), [Weaving](#weaving)

## Weaving {#weaving}

A join point is a well-defined event in program execution, such as method invocation. A pointcut selects join points; advice specifies action. Weaving combines aspect and base program at compile time, load time or through an appropriate runtime mechanism. Supported join points depend on the implementation.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Advice](#advice), [Aspect](#aspect), [Crosscutting Concern](#crosscutting-concern), [Join Point](#join-point), [Pointcut](#pointcut)

## Crosscutting Concern {#crosscutting-concern}

Logging, authorization, transactions and monitoring frequently affect many modules. Scattering duplicates implementation across components; tangling combines unrelated concerns in one component. AOP separates a concern into an aspect and defines where it applies.

**Lectures:** [8. Aspect-oriented programming](../lectures/08.md)

**Related:** [Advice](#advice), [Aspect](#aspect), [Join Point](#join-point), [Pointcut](#pointcut), [Weaving](#weaving)

## Call Pointcut {#call-pointcut}

AspectJ is an aspect-oriented extension to Java. An aspect may contain named pointcuts, advice and inter-type declarations. Before advice at a call join point runs after argument evaluation but before invocation. After returning and after throwing distinguish normal and abnormal completion; plain after has finally-like behavior.

**Lectures:** [9. AspectJ language I](../lectures/09.md)

**Related:** [After Advice](#after-advice), [Context Binding](#context-binding), [Execution Pointcut](#execution-pointcut), [Pointcut Pattern](#pointcut-pattern)

## Execution Pointcut {#execution-pointcut}

get and set select field reads and writes; staticinitialization selects static initialization; handler selects exception handler execution. within and withincode restrict lexical context. this, target and args match or bind runtime context. Combine expressions using &&, || and !.

**Lectures:** [9. AspectJ language I](../lectures/09.md)

**Related:** [After Advice](#after-advice), [Call Pointcut](#call-pointcut), [Context Binding](#context-binding), [Pointcut Pattern](#pointcut-pattern)

## Context Binding {#context-binding}

get and set select field reads and writes; staticinitialization selects static initialization; handler selects exception handler execution. within and withincode restrict lexical context. this, target and args match or bind runtime context. Combine expressions using &&, || and !.

**Lectures:** [9. AspectJ language I](../lectures/09.md)

**Related:** [After Advice](#after-advice), [Call Pointcut](#call-pointcut), [Execution Pointcut](#execution-pointcut), [Pointcut Pattern](#pointcut-pattern)

## Pointcut Pattern {#pointcut-pattern}

AspectJ is an aspect-oriented extension to Java. An aspect may contain named pointcuts, advice and inter-type declarations. Before advice at a call join point runs after argument evaluation but before invocation. After returning and after throwing distinguish normal and abnormal completion; plain after has finally-like behavior.

**Lectures:** [9. AspectJ language I](../lectures/09.md)

**Related:** [After Advice](#after-advice), [Call Pointcut](#call-pointcut), [Context Binding](#context-binding), [Execution Pointcut](#execution-pointcut)

## After Advice {#after-advice}

AspectJ is an aspect-oriented extension to Java. An aspect may contain named pointcuts, advice and inter-type declarations. Before advice at a call join point runs after argument evaluation but before invocation. After returning and after throwing distinguish normal and abnormal completion; plain after has finally-like behavior.

**Lectures:** [9. AspectJ language I](../lectures/09.md)

**Related:** [Call Pointcut](#call-pointcut), [Context Binding](#context-binding), [Execution Pointcut](#execution-pointcut), [Pointcut Pattern](#pointcut-pattern)

## Cflow {#cflow}

cflow(P) selects join points in the dynamic control flow of P, including the entry; cflowbelow(P) excludes the entry itself. They support context-sensitive behavior but may add runtime overhead. if(booleanExpression) applies a dynamic condition.

**Lectures:** [10. AspectJ language II](../lectures/10.md)

**Related:** [Around Advice](#around-advice), [Declare Error](#declare-error), [Inter Type Declaration](#inter-type-declaration), [Memoization](#memoization)

## Around Advice {#around-advice}

Around advice may preserve, transform or replace the result. Calling proceed transfers control to the next advice or original computation. Skipping proceed prevents the base operation. Respect argument binding, checked exceptions, return types and ordering.

**Lectures:** [10. AspectJ language II](../lectures/10.md)

**Related:** [Cflow](#cflow), [Declare Error](#declare-error), [Inter Type Declaration](#inter-type-declaration), [Memoization](#memoization)

## Inter Type Declaration {#inter-type-declaration}

Inter-type declarations add members or interfaces to types; declare parents changes inheritance relationships subject to language constraints. declare warning and declare error allow architectural restrictions to be checked during weaving. Keep changes explicit in documentation and inspect woven artifacts.

**Lectures:** [10. AspectJ language II](../lectures/10.md)

**Related:** [Around Advice](#around-advice), [Cflow](#cflow), [Declare Error](#declare-error), [Memoization](#memoization)

## Declare Error {#declare-error}

Inter-type declarations add members or interfaces to types; declare parents changes inheritance relationships subject to language constraints. declare warning and declare error allow architectural restrictions to be checked during weaving. Keep changes explicit in documentation and inspect woven artifacts.

**Lectures:** [10. AspectJ language II](../lectures/10.md)

**Related:** [Around Advice](#around-advice), [Cflow](#cflow), [Inter Type Declaration](#inter-type-declaration), [Memoization](#memoization)

## Memoization {#memoization}

cflow(P) selects join points in the dynamic control flow of P, including the entry; cflowbelow(P) excludes the entry itself. They support context-sensitive behavior but may add runtime overhead. if(booleanExpression) applies a dynamic condition.

**Lectures:** [10. AspectJ language II](../lectures/10.md)

**Related:** [Around Advice](#around-advice), [Cflow](#cflow), [Declare Error](#declare-error), [Inter Type Declaration](#inter-type-declaration)

## Software Product Line {#software-product-line}

A software product line is a family of systems built from shared assets and managed variability. Domain engineering designs common assets and the variability model; application engineering selects features and derives a product. A feature is a customer-visible or technical characteristic relevant to configuration.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Configuration](#configuration), [Feature Constraint](#feature-constraint), [Feature Model](#feature-model), [Uml Profile](#uml-profile), [Variation Point](#variation-point)

## Feature Model {#feature-model}

A software product line is a family of systems built from shared assets and managed variability. Domain engineering designs common assets and the variability model; application engineering selects features and derives a product. A feature is a customer-visible or technical characteristic relevant to configuration.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Configuration](#configuration), [Feature Constraint](#feature-constraint), [Software Product Line](#software-product-line), [Uml Profile](#uml-profile), [Variation Point](#variation-point)

## Variation Point {#variation-point}

Variation points specify loci of choices; variants specify concrete options. UML profiles can model variability through stereotypes, constraints and tagged values. Feature models complement structural class diagrams rather than replace them; map features to implementation assets and test configurations.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Configuration](#configuration), [Feature Constraint](#feature-constraint), [Feature Model](#feature-model), [Software Product Line](#software-product-line), [Uml Profile](#uml-profile)

## Feature Constraint {#feature-constraint}

A requires B means selecting A implies B; A excludes B means they cannot both be selected. Encode selected features as Boolean variables. A configuration is valid if it satisfies all hierarchical and cross-tree constraints. SAT solving can identify dead features, inconsistencies and valid completions.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Configuration](#configuration), [Feature Model](#feature-model), [Software Product Line](#software-product-line), [Uml Profile](#uml-profile), [Variation Point](#variation-point)

## Configuration {#configuration}

A software product line is a family of systems built from shared assets and managed variability. Domain engineering designs common assets and the variability model; application engineering selects features and derives a product. A feature is a customer-visible or technical characteristic relevant to configuration.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Feature Constraint](#feature-constraint), [Feature Model](#feature-model), [Software Product Line](#software-product-line), [Uml Profile](#uml-profile), [Variation Point](#variation-point)

## Uml Profile {#uml-profile}

Variation points specify loci of choices; variants specify concrete options. UML profiles can model variability through stereotypes, constraints and tagged values. Feature models complement structural class diagrams rather than replace them; map features to implementation assets and test configurations.

**Lectures:** [11. Feature modeling and software product lines](../lectures/11.md)

**Related:** [Configuration](#configuration), [Feature Constraint](#feature-constraint), [Feature Model](#feature-model), [Software Product Line](#software-product-line), [Variation Point](#variation-point)
