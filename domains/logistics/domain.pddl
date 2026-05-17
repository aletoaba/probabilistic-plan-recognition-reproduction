(define (domain logistics)
  (:requirements :strips)

  (:predicates
    (at ?obj ?loc)
    (in ?pkg ?truck)
  )

  (:action load
    :parameters (?pkg ?truck ?loc)
    :precondition (and
      (at ?pkg ?loc)
      (at ?truck ?loc)
    )
    :effect (and
      (in ?pkg ?truck)
      (not (at ?pkg ?loc))
    )
  )

  (:action unload
    :parameters (?pkg ?truck ?loc)
    :precondition (and
      (in ?pkg ?truck)
      (at ?truck ?loc)
    )
    :effect (and
      (at ?pkg ?loc)
      (not (in ?pkg ?truck))
    )
  )

  (:action drive
    :parameters (?truck ?from ?to)
    :precondition (at ?truck ?from)
    :effect (and
      (at ?truck ?to)
      (not (at ?truck ?from))
    )
  )
)